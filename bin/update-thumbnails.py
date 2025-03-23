#!/usr/bin/env python3

from PIL import Image
import os
import glob

MAX_WIDTH = 1000
MAX_HEIGHT = 300

def is_image(fn):
    if '.thumb.' in fn:
        return False

    if os.path.splitext(fn)[1] in ('.jpg', '.jpeg', '.png'):
        return True

    return False


def should_update_thumbnail(fn, thumb_fn):
    if not os.path.exists(thumb_fn):
        return True

    return os.stat(fn).st_mtime > os.stat(thumb_fn).st_mtime


def process_image(fn):
    dst = os.path.splitext(fn)[0] + '.thumb' + os.path.splitext(fn)[1]

    if not should_update_thumbnail(fn, dst):
        return

    if dst.endswith('.png'):
        format = 'PNG'
    else:
        format = 'JPEG'

    print(f"Processing image {fn}")

    try:
        img = Image.open(fn)
        img.thumbnail((MAX_WIDTH, MAX_HEIGHT))
        img.save(dst, format)
    except Exception as e:
        print(f"Error processing image {fn}: {e}")
        if os.path.exists(dst):
            os.unlink(dst)
        return


def main():
    for fn in glob.glob('images/*'):
        if is_image(fn):
            process_image(fn)


if __name__ == "__main__":
    main()
