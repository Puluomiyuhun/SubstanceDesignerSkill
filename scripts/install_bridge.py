"""Install the bundled bridge, preserving a dated backup of any existing copy."""
import argparse
from datetime import datetime
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = Path.home() / 'Documents/Adobe/Adobe Substance 3D Designer/python/sduserplugins'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plugins-dir', type=Path, default=DEFAULT)
    parser.add_argument('--backup-dir', type=Path, required=True)
    args = parser.parse_args()
    source = ROOT / 'sd_plugin/claude_bridge'
    target = args.plugins_dir.resolve() / 'claude_bridge'
    if target.exists():
        backup = args.backup_dir.resolve() / ('claude_bridge_' + datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
        shutil.copytree(target, backup, ignore=shutil.ignore_patterns('__pycache__', 'session.json', 'session.tmp'))
        print('Backup: ' + str(backup))
    target.mkdir(parents=True, exist_ok=True)
    for item in source.iterdir():
        if item.is_file() and item.suffix in ('.py', '.json') and item.name not in ('session.json', 'session.tmp'):
            shutil.copy2(item, target / item.name)
    print('Installed: ' + str(target))
    print('Load/reload claude_bridge in Designer Tools > Plugin Manager; enable autoload.')

if __name__ == '__main__':
    main()
