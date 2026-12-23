#!/usr/bin/env python3
"""Publication d'un lieu Roblox et synchronisation des passes / produits développeur
par l'API Open Cloud. Bibliothèque standard uniquement (Python 3.9+).

La clé est lue dans la variable d'environnement ROBLOX_API_KEY. Elle n'est jamais
affichée ni écrite sur disque.

Commandes :
  list     --manifest M                      liste les passes et produits existants
  sync     --manifest M [--dry-run]          crée ce qui manque, met à jour ce qui a changé
  publish  --manifest M --file F [--save-only]   envoie un .rbxl / .rbxlx
  luau     --manifest M                      régénère le module Luau depuis le fichier .lock

Voir references/open-cloud.md pour le format du manifeste.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

API = "https://apis.roblox.com"
NAME_MAX = 50
DESC_MAX = 1000
IMAGE_MAX = 5 * 1024 * 1024


class ApiError(RuntimeError):
    def __init__(self, status: int, body: str):
        self.status = status
        self.body = body
        super().__init__(f"HTTP {status}: {body[:500]}")


def api_key() -> str:
    key = os.environ.get("ROBLOX_API_KEY", "").strip()
    if not key:
        sys.exit(
            "ROBLOX_API_KEY est absente de l'environnement.\n"
            "Crée la clé sur https://create.roblox.com/dashboard/credentials puis, dans ce terminal :\n"
            "  export ROBLOX_API_KEY='…'      (bash / WSL)\n"
            "  $env:ROBLOX_API_KEY = '…'      (PowerShell)\n"
            "Ne la colle pas dans la conversation ni dans le dépôt."
        )
    return key


def multipart(fields: dict[str, str], files: dict[str, tuple[str, bytes, str]]) -> tuple[bytes, str]:
    """Encode un corps multipart/form-data. files : champ -> (nom, octets, type MIME)."""
    boundary = "----roblox-deploy-" + uuid.uuid4().hex
    out = bytearray()
    for name, value in fields.items():
        out += f"--{boundary}\r\n".encode()
        out += f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode()
        out += str(value).encode("utf-8") + b"\r\n"
    for name, (filename, data, ctype) in files.items():
        safe = filename.replace('"', "")
        out += f"--{boundary}\r\n".encode()
        out += f'Content-Disposition: form-data; name="{name}"; filename="{safe}"\r\n'.encode()
        out += f"Content-Type: {ctype}\r\n\r\n".encode()
        out += data + b"\r\n"
    out += f"--{boundary}--\r\n".encode()
    return bytes(out), f"multipart/form-data; boundary={boundary}"


def request(method: str, path: str, *, fields=None, files=None, retries: int = 4):
    """Appel HTTP avec reprise sur 429 et 5xx. Renvoie le JSON décodé, ou None si le corps est vide."""
    url = path if path.startswith("http") else API + path
    headers = {"x-api-key": api_key(), "Accept": "application/json"}
    data = None
    if fields is not None or files is not None:
        data, ctype = multipart(fields or {}, files or {})
        headers["Content-Type"] = ctype
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                raw = resp.read()
                return json.loads(raw) if raw.strip() else None
        except urllib.error.HTTPError as err:
            body = err.read().decode("utf-8", "replace")
            if err.code in (429, 500, 502, 503, 504) and attempt < retries:
                wait = float(err.headers.get("Retry-After") or 2 ** attempt)
                time.sleep(min(wait, 30))
                continue
            raise ApiError(err.code, body) from None
        except urllib.error.URLError as err:
            if attempt < retries:
                time.sleep(2 ** attempt)
                continue
            sys.exit(f"Réseau : impossible de joindre {url} ({err.reason}).")


def explain(err: ApiError, what: str) -> str:
    hints = {
        401: "clé invalide ou expirée",
        403: "la clé n'a pas la permission nécessaire pour cette expérience (voir references/open-cloud.md)",
        404: "universeId, placeId ou identifiant introuvable",
        409: "conflit : un élément porte déjà ce nom, ou il est en cours de modification",
        415: "le corps doit être en multipart/form-data",
    }
    return f"{what} : {hints.get(err.status, 'erreur')} — {err}"


# ---------------------------------------------------------------- manifeste

def load_manifest(path: Path) -> dict:
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"Manifeste introuvable : {path}")
    except json.JSONDecodeError as err:
        sys.exit(f"Manifeste illisible ({path}) : {err}")
    problems = validate(manifest, path.parent)
    if problems:
        sys.exit("Manifeste invalide :\n- " + "\n- ".join(problems))
    return manifest


def validate(manifest: dict, base: Path) -> list[str]:
    problems = []
    if not isinstance(manifest.get("universeId"), int):
        problems.append("universeId doit être un nombre entier")
    seen_keys: set[str] = set()
    for kind in ("passes", "products"):
        seen_names: set[str] = set()
        for item in manifest.get(kind, []):
            label = f"{kind} « {item.get('key', '?')} »"
            key, name = item.get("key"), item.get("name")
            if not key or not isinstance(key, str) or not key.replace("_", "").isalnum() or key[0].isdigit():
                problems.append(f"{label} : key doit être un identifiant Luau (lettres, chiffres, _)")
            elif key in seen_keys:
                problems.append(f"{label} : key en double")
            seen_keys.add(key or "")
            if not name or len(name) > NAME_MAX:
                problems.append(f"{label} : name obligatoire, {NAME_MAX} caractères au plus")
            elif name in seen_names:
                problems.append(f"{label} : deux {kind} portent le nom « {name} »")
            seen_names.add(name or "")
            if len(item.get("description", "")) > DESC_MAX:
                problems.append(f"{label} : description de plus de {DESC_MAX} caractères")
            price = item.get("price")
            if price is not None and (not isinstance(price, int) or isinstance(price, bool) or price < 1):
                problems.append(f"{label} : price doit être un entier de Robux, 1 ou plus")
            if item.get("forSale", True) and price is None:
                problems.append(f"{label} : en vente mais sans price")
            icon = item.get("icon")
            if icon:
                icon_path = base / icon
                if not icon_path.is_file():
                    problems.append(f"{label} : image introuvable ({icon})")
                elif icon_path.stat().st_size > IMAGE_MAX:
                    problems.append(f"{label} : image de plus de 5 Mo")
    return problems


def lock_path(manifest_path: Path) -> Path:
    return manifest_path.with_name(manifest_path.stem + ".lock.json")


def load_lock(manifest_path: Path) -> dict:
    path = lock_path(manifest_path)
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"passes": {}, "products": {}}


# ---------------------------------------------------------------- API passes / produits

KINDS = {
    "passes": {
        "list": "/game-passes/v1/universes/{u}/game-passes/creator",
        "create": "/game-passes/v1/universes/{u}/game-passes",
        "update": "/game-passes/v1/universes/{u}/game-passes/{id}",
        "array": "gamePasses",
        "id": "gamePassId",
        "delay": 0.25,   # 5 écritures par seconde au plus
        "label": "passe",
    },
    "products": {
        "list": "/developer-products/v2/universes/{u}/developer-products/creator",
        "create": "/developer-products/v2/universes/{u}/developer-products",
        "update": "/developer-products/v2/universes/{u}/developer-products/{id}",
        "array": "developerProducts",
        "id": "productId",
        "delay": 0.4,    # 3 écritures par seconde au plus
        "label": "produit",
    },
}


def list_remote(kind: str, universe: int) -> list[dict]:
    spec = KINDS[kind]
    items, token = [], None
    while True:
        path = spec["list"].format(u=universe) + "?pageSize=50"
        if token:
            path += "&pageToken=" + urllib.request.quote(token)
        page = request("GET", path) or {}
        items += page.get(spec["array"], [])
        token = page.get("nextPageToken")
        if not token:
            return items


def remote_price(item: dict):
    return (item.get("priceInformation") or {}).get("defaultPriceInRobux")


def form_fields(item: dict) -> dict[str, str]:
    fields = {"name": item["name"], "description": item.get("description", "")}
    for_sale = item.get("forSale", True)
    fields["isForSale"] = "true" if for_sale else "false"
    if item.get("price") is not None:
        fields["price"] = str(item["price"])
    return fields


def icon_file(item: dict, base: Path):
    icon = item.get("icon")
    if not icon:
        return {}
    path = base / icon
    ctype = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return {"imageFile": (path.name, path.read_bytes(), ctype)}


def diff(item: dict, remote: dict) -> list[str]:
    changes = []
    if (remote.get("description") or "") != item.get("description", ""):
        changes.append("description")
    if item.get("price") is not None and remote_price(remote) != item["price"]:
        changes.append(f"prix {remote_price(remote)} → {item['price']}")
    if bool(remote.get("isForSale")) != bool(item.get("forSale", True)):
        changes.append("mise en vente" if item.get("forSale", True) else "retrait de la vente")
    return changes


def sync(manifest_path: Path, dry_run: bool, push_icons: bool) -> None:
    manifest = load_manifest(manifest_path)
    universe = manifest["universeId"]
    base = manifest_path.parent
    lock = load_lock(manifest_path)
    report = []

    for kind, spec in KINDS.items():
        wanted = manifest.get(kind, [])
        if not wanted:
            continue
        try:
            remote = list_remote(kind, universe)
        except ApiError as err:
            sys.exit(explain(err, f"Lecture des {spec['label']}s"))
        by_id = {str(r[spec["id"]]): r for r in remote}
        by_name: dict[str, list[dict]] = {}
        for r in remote:
            by_name.setdefault(r.get("name", ""), []).append(r)

        for item in wanted:
            key = item["key"]
            known_id = str(lock.get(kind, {}).get(key, ""))
            current = by_id.get(known_id)
            if current is None:
                same_name = by_name.get(item["name"], [])
                if len(same_name) > 1:
                    ids = ", ".join(str(r[spec["id"]]) for r in same_name)
                    sys.exit(
                        f"{len(same_name)} {spec['label']}s s'appellent déjà « {item['name']} » ({ids}). "
                        f"Indique lequel garder dans {lock_path(manifest_path).name} "
                        f'("{kind}": {{"{key}": <id>}}) puis relance.'
                    )
                current = same_name[0] if same_name else None

            try:
                if current is None:
                    if dry_run:
                        report.append(("À CRÉER", spec["label"], item["name"], item.get("price"), "—"))
                        continue
                    created = request("POST", spec["create"].format(u=universe),
                                      fields=form_fields(item), files=icon_file(item, base))
                    new_id = created[spec["id"]]
                    lock.setdefault(kind, {})[key] = new_id
                    save_lock(manifest_path, lock)   # tout de suite : une création ne s'annule pas
                    report.append(("créé", spec["label"], item["name"], item.get("price"), new_id))
                else:
                    current_id = current[spec["id"]]
                    lock.setdefault(kind, {})[key] = current_id
                    changes = diff(item, current)
                    renamed = current.get("name") != item["name"]
                    if renamed:
                        changes.insert(0, f"nom « {current.get('name')} » → « {item['name']} »")
                    files = icon_file(item, base) if push_icons else {}
                    if files:
                        changes.append("image")
                    if not changes:
                        report.append(("inchangé", spec["label"], item["name"], remote_price(current), current_id))
                        continue
                    if dry_run:
                        report.append(("À MODIFIER : " + ", ".join(changes), spec["label"],
                                       item["name"], item.get("price"), current_id))
                        continue
                    request("PATCH", spec["update"].format(u=universe, id=current_id),
                            fields=form_fields(item), files=files)
                    report.append(("modifié : " + ", ".join(changes), spec["label"],
                                   item["name"], item.get("price"), current_id))
                time.sleep(spec["delay"])
            except ApiError as err:
                save_lock(manifest_path, lock)
                sys.exit(explain(err, f"{spec['label']} « {item['name']} »"))

        extra = [r for r in remote
                 if str(r[spec["id"]]) not in {str(v) for v in lock.get(kind, {}).values()}]
        for r in extra:
            report.append(("hors manifeste (laissé tel quel)", spec["label"], r.get("name"),
                           remote_price(r), r[spec["id"]]))

    if not dry_run:
        save_lock(manifest_path, lock)
        out = write_luau(manifest_path, manifest, lock)
        print(f"Identifiants : {lock_path(manifest_path)}")
        print(f"Module Luau  : {out}")
    else:
        print("Simulation : rien n'a été créé ni modifié.")
    print()
    print(f"{'ÉTAT':<44} {'TYPE':<8} {'NOM':<34} {'PRIX':>6}  ID")
    for state, label, name, price, ident in report:
        print(f"{state:<44.44} {label:<8} {str(name):<34.34} {str(price if price is not None else '—'):>6}  {ident}")


def save_lock(manifest_path: Path, lock: dict) -> None:
    lock_path(manifest_path).write_text(
        json.dumps(lock, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_luau(manifest_path: Path, manifest: dict, lock: dict) -> Path:
    out = manifest_path.parent / manifest.get("luauOutput", "MonetizationIds.luau")
    lines = [
        "-- Généré par roblox_cloud.py : ne pas modifier à la main.",
        f"-- Source : {manifest_path.name} (universeId {manifest['universeId']})",
        "return table.freeze({",
    ]
    for kind, title in (("passes", "Passes"), ("products", "Products")):
        lines.append(f"\t{title} = table.freeze({{")
        for item in manifest.get(kind, []):
            ident = lock.get(kind, {}).get(item["key"], 0)
            price = item.get("price")
            comment = f" -- {item['name']}" + (f", {price} R$" if price is not None else "")
            lines.append(f"\t\t{item['key']} = {ident},{comment}")
        lines.append("\t}),")
    lines.append("})")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def cmd_list(manifest_path: Path) -> None:
    manifest = load_manifest(manifest_path)
    for kind, spec in KINDS.items():
        try:
            items = list_remote(kind, manifest["universeId"])
        except ApiError as err:
            sys.exit(explain(err, f"Lecture des {spec['label']}s"))
        print(f"{spec['label'].capitalize()}s : {len(items)}")
        for r in items:
            sale = "en vente" if r.get("isForSale") else "hors vente"
            print(f"  {r[spec['id']]:<14} {str(remote_price(r) or '—'):>6} R$  {sale:<10} {r.get('name')}")


# ---------------------------------------------------------------- publication

BLOCKING_CLASSES = ("SurfaceAppearance", "PartOperation", "UnionOperation", "NegateOperation",
                    "IntersectOperation", "EditableImage", "EditableMesh", "WrapLayer", "WrapTarget")


def blocking_instances(data: bytes) -> list[str]:
    """Classes que l'API de publication ne met pas à jour. Les noms de classe sont en clair
    dans un .rbxlx ; dans un .rbxl binaire les blocs sont compressés, la recherche peut donc
    ne rien voir : une liste vide n'est pas une garantie."""
    return [name for name in BLOCKING_CLASSES if name.encode() in data]


def publish(manifest_path: Path, file: Path, save_only: bool, force: bool) -> None:
    manifest = load_manifest(manifest_path)
    place = manifest.get("placeId")
    if not isinstance(place, int):
        sys.exit("placeId manquant dans le manifeste.")
    if not file.is_file():
        sys.exit(f"Fichier introuvable : {file}")
    suffix = file.suffix.lower()
    if suffix not in (".rbxl", ".rbxlx"):
        sys.exit("Le fichier doit être un .rbxl ou un .rbxlx.")
    data = file.read_bytes()
    found = blocking_instances(data)
    if found and not force:
        sys.exit(
            "Ce lieu contient " + ", ".join(found) + " : l'API ne met pas ces lieux à jour.\n"
            "Publie depuis Studio (Fichier → Publier sur Roblox), ou relance avec --force si tu sais "
            "que ces instances n'y sont pas vraiment."
        )
    ctype = "application/xml" if suffix == ".rbxlx" else "application/octet-stream"
    meta = {"assetId": place, "assetType": "Place", "published": not save_only}
    try:
        started = request("PATCH", f"/assets/v1/assets/{place}",
                          fields={"request": json.dumps(meta)},
                          files={"fileContent": (file.name, data, ctype)})
    except ApiError as err:
        sys.exit(explain(err, "Publication"))
    operation = (started or {}).get("path")
    if not operation:
        sys.exit(f"Réponse inattendue : {started}")
    print(f"Envoi accepté ({len(data) / 1e6:.1f} Mo), traitement en cours…")
    for _ in range(60):
        time.sleep(2)
        try:
            state = request("GET", f"/assets/v1/{operation}") or {}
        except ApiError as err:
            sys.exit(explain(err, "Suivi de la publication"))
        if state.get("done"):
            if state.get("error"):
                sys.exit(f"Échec : {state['error'].get('message', state['error'])}")
            result = state.get("response", {})
            word = "publiée" if result.get("isPublished", not save_only) else "enregistrée (non publiée)"
            print(f"Version {result.get('revisionId', '?')} {word} pour le lieu {place}.")
            return
    sys.exit(f"Toujours en cours après 2 minutes. Opération : {operation}. Vérifie l'historique des versions.")


# ---------------------------------------------------------------- CLI

def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("list", "sync", "publish", "luau"):
        p = sub.add_parser(name)
        p.add_argument("--manifest", type=Path, default=Path("monetization.json"))
        if name == "sync":
            p.add_argument("--dry-run", action="store_true", help="montre ce qui serait fait, sans rien écrire")
            p.add_argument("--push-icons", action="store_true",
                           help="renvoie aussi les images des éléments déjà créés")
        if name == "publish":
            p.add_argument("--file", type=Path, required=True)
            p.add_argument("--save-only", action="store_true", help="enregistre la version sans la publier")
            p.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)
    if args.cmd == "list":
        cmd_list(args.manifest)
    elif args.cmd == "sync":
        sync(args.manifest, args.dry_run, args.push_icons)
    elif args.cmd == "publish":
        publish(args.manifest, args.file, args.save_only, args.force)
    elif args.cmd == "luau":
        manifest = load_manifest(args.manifest)
        print(write_luau(args.manifest, manifest, load_lock(args.manifest)))


if __name__ == "__main__":
    main()
