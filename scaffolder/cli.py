from __future__ import annotations
import argparse
from pathlib import Path
import re
from .util import assert_exists, safe_mkdir, next_index_in
from .core import copy_and_render, choose_T_template
from .tokens import tokens_semestre, tokens_sequence, tokens_T
from .types_map import TYPES, DocType

def cmd_t(args):
    inferred_branch = args.type if args.type else None
    tpl_root = args.templates

    seq_path = args.sequence_path
    assert_exists(seq_path, "séquence cible")

    dtype: DocType = TYPES[args.type]

    if args.auto or args.num is None:
        regex = re.compile(rf"^{dtype.prefix}(\d{{2}})_")
        num = next_index_in(seq_path, regex)
    else:
        num = args.num

    tok = tokens_T(num, args.titre, dtype)
    src = choose_T_template(tpl_root, dtype.prefix, args.titre, inferred_branch)
    assert_exists(src, "modèle T")

    dst = seq_path / f"{tok['TXX_template']}"
    if not args.dry_run:
        safe_mkdir(dst, force=args.force)
    copy_and_render(src, dst, tok, dry_run=args.dry_run)

    generic_tex = dst / "TXX_template.tex"
    if generic_tex.exists():
        main_dst = dst / f"{dtype.prefix}{tok['__T_NUM__']}_{tok['template']}.tex"
        if args.dry_run:
            print(f"[DRY] mv {generic_tex} -> {main_dst}")
        else:
            generic_tex.rename(main_dst)

    print(f"[OK] {dtype.prefix} créé: {dst}")


def main():
    """Entry point for scaffolder command."""
    parser = argparse.ArgumentParser(
        description="Générateur de structure LaTeX pour supports pédagogiques"
    )
    subparsers = parser.add_subparsers(dest='command', help='Commandes disponibles')

    # Sous-commande 't' (document)
    parser_t = subparsers.add_parser('t', help='Créer un document (TP, TD, Cours, etc.)')
    parser_t.add_argument('type', choices=list(TYPES.keys()), help='Type de document')
    parser_t.add_argument('titre', help='Titre du document')
    parser_t.add_argument('--num', type=int, help='Numéro forcé')
    parser_t.add_argument('--auto', action='store_true', help='Numérotation automatique')
    parser_t.add_argument('--force', action='store_true', help='Écraser si existe')
    parser_t.add_argument('--dry-run', action='store_true', help='Simulation sans création')
    parser_t.add_argument('--sequence-path', type=Path, default=Path.cwd(),
                         help='Chemin séquence (défaut: répertoire courant)')
    parser_t.add_argument('--templates', type=Path, default=Path('templates'),
                         help='Chemin templates')

    args = parser.parse_args()

    if args.command == 't':
        cmd_t(args)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
