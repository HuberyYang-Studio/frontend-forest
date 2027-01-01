"""只打包按接收端规则核验过的文件，传输前再按相同规则解包比对。"""
import sys
import zipfile
from pathlib import Path

from studio_publish import fingerprint, health_paths, need, read_tree, unpack


def initial_packet(files):
    return {'index.html': files['index.html'], 'studio-tree.sha256.txt': fingerprint(files).encode()}


def write_packet(dest, files):
    with zipfile.ZipFile(dest, 'x', zipfile.ZIP_STORED) as out:
        for name, data in sorted(files.items()):
            out.writestr(name, data)
    with dest.open('rb') as stream:
        need(unpack(stream) == files)


def pack(root, dest, key, initial=None):
    files = read_tree(root)
    health_paths(files, [['/', 'index.html']], key == 'forest')
    write_packet(dest, files)
    if initial is not None:
        write_packet(initial, initial_packet(files))
    print('package', key, len(files), sum(map(len, files.values())), fingerprint(files))


if __name__ == '__main__':
    pack(Path(sys.argv[1]).absolute(), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4]) if len(sys.argv) == 5 else None)
