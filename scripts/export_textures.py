"""Compatibility export helper using the running Designer bridge."""
import argparse
import json
from sd_bridge import call

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output_dir')
    parser.add_argument('--format', default='png')
    parser.add_argument('--graph-id')
    parser.add_argument('--resolution', type=int)
    args = parser.parse_args()
    params = {k: v for k, v in vars(args).items() if v is not None}
    print(json.dumps(call('export_textures', params), ensure_ascii=False, indent=2))
