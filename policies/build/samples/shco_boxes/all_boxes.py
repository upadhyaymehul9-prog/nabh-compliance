# -*- coding: utf-8 -*-
"""Boxes 1-3 from the chapter factory + box 4 ("Words used in this record") from words.py."""
import words


def wrap(base_make, purpose_make):
    def make(r):
        boxes = list(base_make(r))
        name, code, num, title, codes, shows, cols, example, refs = r
        extra = " ".join(purpose_make(r)) if purpose_make else ""
        b4 = words.box(name, title, boxes[0][1], cols, example, extra)
        if b4:
            boxes.append(b4)
        return boxes
    return make
