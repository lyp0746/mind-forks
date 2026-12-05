# -*- coding: utf-8 -*-
"""mind-forks 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'mind-forks'

FRONT = [
    ('总纲\u3000人心是一台有限的机器', 'front_finitude.html', 'finitude'),
    ('导论\u3000心理学为什么总在重新发现彼此', 'front_intro.html', 'intro'),
    ('怎么读这本书：四种读者，四条路线', 'front_howto.html', 'howto'),
    ('六个核心一页速查', 'front_quick.html', 'quick'),
]

BACK = [
    ('尾声\u3000六核之后：心理学还会再分岔', 'back_epilogue.html', 'apxe'),
    ('后记\u3000写给准备走进咨询室的人', 'back_postscript.html', 'apxp'),
    ('本系列（九本书）', 'back_series.html', 'apxs'),
    ('术语表', 'back_glossary.html', 'apxg'),
    ('参考文献与延伸阅读', 'back_references.html', 'apxr'),
    ('附录 B\u3000数据与复现', 'appendix_b.html', 'apxB'),
    ('附录 C\u3000协议与稳健性', 'appendix_c.html', 'apxC'),
    ('附录 D\u3000可证伪登记簿', 'appendix_d.html', 'apxD'),
    ('附录 E\u3000工具与清单', 'appendix_e.html', 'apxE'),
    ('附录 F\u3000否证线总表', 'appendix_f.html', 'apxF'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
