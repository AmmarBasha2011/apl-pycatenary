"""مولّد تلقائياً — مكتبة pycatenary لـ APL.

مكتبة pycatenary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycatenary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCATENARY_FUNCS = {
    "بيكاتيناري_روت_فيندينج_بارتلي_ليفتيد_ريجيد": "pycatenary.root_finding.partly_lifted_rigid",
    "بيكاتيناري_روت_فيندينج_بارتلي_ليفتيد_يلاستيك": "pycatenary.root_finding.partly_lifted_elastic",
    "بيكاتيناري_روت_فيندينج_بيسيكتيون": "pycatenary.root_finding.bisection",
    "بيكاتيناري_روت_فيندينج_جلب_روت_ا": "pycatenary.root_finding.get_root_a",
    "بيكاتيناري_روت_فيندينج_ستريغت_يلاستيك": "pycatenary.root_finding.straight_elastic",
    "بيكاتيناري_روت_فيندينج_فولي_ليفتيد_ريجيد": "pycatenary.root_finding.fully_lifted_rigid",
    "بيكاتيناري_روت_فيندينج_فولي_ليفتيد_يلاستيك": "pycatenary.root_finding.fully_lifted_elastic",
    "بيكاتيناري_روت_فيندينج_نوفلور_ريجيد": "pycatenary.root_finding.nofloor_rigid",
    "بيكاتيناري_روت_فيندينج_نوفلور_يلاستيك": "pycatenary.root_finding.nofloor_elastic",
    "بيكاتيناري_روت_فيندينج_نيوتون_رافسون": "pycatenary.root_finding.newton_raphson",
    "بيكاتيناري_روت_فيندينج_ينتيجرات_تينسيون": "pycatenary.root_finding.integrate_tension",
    "بيكاتيناري_كابل_مورينج_سطر": "pycatenary.cable.MooringLine",
    "بيكاتيناري_كابل_مورينج_سطر_بلوت": "pycatenary.cable.MooringLine.plot",
    "بيكاتيناري_كابل_مورينج_سطر_بلوت_2_D": "pycatenary.cable.MooringLine.plot2D",
    "بيكاتيناري_كابل_مورينج_سطر_بلوت_2_د": "pycatenary.cable.MooringLine.plot_2d",
    "بيكاتيناري_كابل_مورينج_سطر_بلوت_3_D": "pycatenary.cable.MooringLine.plot3D",
    "بيكاتيناري_كابل_مورينج_سطر_بلوت_3_د": "pycatenary.cable.MooringLine.plot_3d",
    "بيكاتيناري_كابل_مورينج_سطر_جلب_انتشور_بوسيتيون": "pycatenary.cable.MooringLine.get_anchor_position",
    "بيكاتيناري_كابل_مورينج_سطر_جلب_انتشور_فورك": "pycatenary.cable.MooringLine.get_anchor_force",
    "بيكاتيناري_كابل_مورينج_سطر_جلب_بوسيتيون": "pycatenary.cable.MooringLine.get_position",
    "بيكاتيناري_كابل_مورينج_سطر_جلب_تينسيون": "pycatenary.cable.MooringLine.getTension",
    "بيكاتيناري_كابل_مورينج_سطر_جلب_تينسيون_2": "pycatenary.cable.MooringLine.get_tension",
    "بيكاتيناري_كابل_مورينج_سطر_جلب_فيرليد_بوسيتيون": "pycatenary.cable.MooringLine.get_fairlead_position",
    "بيكاتيناري_كابل_مورينج_سطر_جلب_فيرليد_فورك": "pycatenary.cable.MooringLine.get_fairlead_force",
    "بيكاتيناري_كابل_مورينج_سطر_حدّث_اكسيال_ستيفنيس": "pycatenary.cable.MooringLine.update_axial_stiffness",
    "بيكاتيناري_كابل_مورينج_سطر_س_2_كسيز": "pycatenary.cable.MooringLine.s2xyz",
    "بيكاتيناري_كابل_مورينج_سطر_ضبط_انتشور_بوسيتيون": "pycatenary.cable.MooringLine.set_anchor_position",
    "بيكاتيناري_كابل_مورينج_سطر_ضبط_انتشور_كوردس": "pycatenary.cable.MooringLine.setAnchorCoords",
    "بيكاتيناري_كابل_مورينج_سطر_ضبط_فيرليد_بوسيتيون": "pycatenary.cable.MooringLine.set_fairlead_position",
    "بيكاتيناري_كابل_مورينج_سطر_ضبط_فيرليد_كوردس": "pycatenary.cable.MooringLine.setFairleadCoords",
    "بيكاتيناري_كابل_مورينج_سطر_كومبوت_سولوتيون": "pycatenary.cable.MooringLine.computeSolution",
    "بيكاتيناري_كابل_مورينج_سطر_كومبوت_سولوتيون_2": "pycatenary.cable.MooringLine.compute_solution",
    "بيكاتيناري_كاتيناري_جلب_اري": "pycatenary.catenary.get_array",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس": "pycatenary.catenary.CatenaryBase",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس_بلوت": "pycatenary.catenary.CatenaryBase.plot",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس_جلب_تينسيون": "pycatenary.catenary.CatenaryBase.getTension",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس_جلب_تينسيون_2": "pycatenary.catenary.CatenaryBase.get_tension",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس_جلب_حالة": "pycatenary.catenary.CatenaryBase.getState",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس_جلب_فورك_بيجينينج_من_سطر": "pycatenary.catenary.CatenaryBase.get_force_beginning_of_line",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس_جلب_فورك_نهاية_من_سطر": "pycatenary.catenary.CatenaryBase.get_force_end_of_line",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس_س_2_كسي": "pycatenary.catenary.CatenaryBase.s2xy",
    "بيكاتيناري_كاتيناري_كاتيناري_أساس_كومبوت_سولوتيون": "pycatenary.catenary.CatenaryBase.compute_solution",
    "بيكاتيناري_كاتيناري_كاتيناري_ريجيد": "pycatenary.catenary.CatenaryRigid",
    "بيكاتيناري_كاتيناري_كاتيناري_ريجيد_كومبوت_سولوتيون": "pycatenary.catenary.CatenaryRigid.compute_solution",
    "بيكاتيناري_كاتيناري_كاتيناري_يلاستيك": "pycatenary.catenary.CatenaryElastic",
    "بيكاتيناري_كاتيناري_كاتيناري_يلاستيك_كومبوت_سولوتيون": "pycatenary.catenary.CatenaryElastic.compute_solution",
    "بيكاتيناري_وتيلس_ديبريكاتيد": "pycatenary.utils.deprecated",
}

PYCATENARY_CONSTS = {
}

IMPORT_MODULES = ['pycatenary', 'pycatenary.cable', 'pycatenary.catenary', 'pycatenary.root_finding', 'pycatenary.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pycatenary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCATENARY_HELP = [
    "# pycatenary - مكتبة pycatenary للغة APL",
]

_PYCATENARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycatenary_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCATENARY_CONSTS:
        return PYCATENARY_CONSTS[word]
    if word in PYCATENARY_FUNCS:
        return PYCATENARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCATENARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCATENARY_TOKEN.sub(_pycatenary_replace, text)
