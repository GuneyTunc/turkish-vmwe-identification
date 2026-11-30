from pathlib import Path

import pytest

from vmwe import load_config
from vmwe.cupt import read_cupt

# Two sentences: an idiomatic "gözden düşmek" (annotated) and a literal use (not annotated).
SAMPLE = """\
# global.columns = ID FORM LEMMA UPOS XPOS FEATS HEAD DEPREL DEPS MISC PARSEME:MWE
# sent_id = s1
# text = Son olaylardan sonra müdürün gözünden bir anda düştü.
1\tSon\tson\tADJ\tAdj\t_\t2\tamod\t_\t_\t*
2\tolaylardan\tolay\tNOUN\tNoun\tCase=Abl|Number=Plur\t8\tobl\t_\t_\t*
3\tsonra\tsonra\tADP\tPostp\t_\t2\tcase\t_\t_\t*
4\tmüdürün\tmüdür\tNOUN\tNoun\tCase=Gen|Number=Sing\t5\tnmod:poss\t_\t_\t*
5\tgözünden\tgöz\tNOUN\tNoun\tCase=Abl|Number=Sing|Number[psor]=Sing|Person[psor]=3\t8\tobl\t_\t_\t1:VID
6\tbir\tbir\tNUM\tNum\t_\t7\tnummod\t_\t_\t*
7\tanda\tan\tNOUN\tNoun\tCase=Loc|Number=Sing\t8\tobl\t_\t_\t*
8\tdüştü\tdüş\tVERB\tVerb\tPerson=3|Tense=Past\t0\troot\t_\tSpaceAfter=No\t1
9\t.\t.\tPUNCT\tPunc\t_\t8\tpunct\t_\t_\t*

# sent_id = s2
# text = Kontak lensi gözünden düştü.
1\tKontak\tkontak\tNOUN\tNoun\tCase=Nom|Number=Sing\t2\tnmod\t_\t_\t*
2\tlensi\tlens\tNOUN\tNoun\tCase=Nom|Number=Sing|Number[psor]=Sing|Person[psor]=3\t4\tnsubj\t_\t_\t*
3\tgözünden\tgöz\tNOUN\tNoun\tCase=Abl|Number=Sing|Number[psor]=Sing|Person[psor]=3\t4\tobl\t_\t_\t*
4\tdüştü\tdüş\tVERB\tVerb\tPerson=3|Tense=Past\t0\troot\t_\tSpaceAfter=No\t*
5\t.\t.\tPUNCT\tPunc\t_\t4\tpunct\t_\t_\t*

"""


@pytest.fixture
def sample_path(tmp_path: Path) -> Path:
    p = tmp_path / "sample.cupt"
    p.write_text(SAMPLE, encoding="utf-8", newline="\n")
    return p


@pytest.fixture
def sample(sample_path):
    return read_cupt(sample_path)


@pytest.fixture
def cfg():
    return load_config()
