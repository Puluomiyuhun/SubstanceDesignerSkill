"""Compatibility helper; run with system Python, with Designer bridge loaded."""
import json
from sd_bridge import call

if __name__ == '__main__':
    print(json.dumps(call('add_blend_node', {'blending_mode': 'copy', 'opacity': 1.0}), ensure_ascii=False, indent=2))
