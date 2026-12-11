"""مولّد تلقائياً — مكتبة molecule_vagrant لـ APL.

مكتبة molecule_vagrant للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molecule_vagrant، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLECULE_VAGRANT_FUNCS = {
    "موليكول_فاجرانت_دريفير_فاجرانت": "molecule_vagrant.driver.Vagrant",
    "موليكول_فاجرانت_دريفير_فاجرانت_انسيبل_كونيكتيون_خيارات": "molecule_vagrant.driver.Vagrant.ansible_connection_options",
    "موليكول_فاجرانت_دريفير_فاجرانت_تيمبلات_دير": "molecule_vagrant.driver.Vagrant.template_dir",
    "موليكول_فاجرانت_دريفير_فاجرانت_سانيتي_تشيكس": "molecule_vagrant.driver.Vagrant.sanity_checks",
    "موليكول_فاجرانت_دريفير_فاجرانت_لوجين_خيارات": "molecule_vagrant.driver.Vagrant.login_options",
    "موليكول_فاجرانت_دريفير_فاجرانت_مودوليس_دير": "molecule_vagrant.driver.Vagrant.modules_dir",
    "موليكول_فاجرانت_مودوليس_فاجرانت_فاجرانت_كلينت": "molecule_vagrant.modules.vagrant.VagrantClient",
    "موليكول_فاجرانت_مودوليس_فاجرانت_فاجرانت_كلينت_ديستروي": "molecule_vagrant.modules.vagrant.VagrantClient.destroy",
    "موليكول_فاجرانت_مودوليس_فاجرانت_فاجرانت_كلينت_ستداوت_كم": "molecule_vagrant.modules.vagrant.VagrantClient.stdout_cm",
    "موليكول_فاجرانت_مودوليس_فاجرانت_فاجرانت_كلينت_ستدير_كم": "molecule_vagrant.modules.vagrant.VagrantClient.stderr_cm",
    "موليكول_فاجرانت_مودوليس_فاجرانت_فاجرانت_كلينت_هالت": "molecule_vagrant.modules.vagrant.VagrantClient.halt",
    "موليكول_فاجرانت_مودوليس_فاجرانت_فاجرانت_كلينت_وب": "molecule_vagrant.modules.vagrant.VagrantClient.up",
    "موليكول_فاجرانت_مودوليس_فاجرانت_مين": "molecule_vagrant.modules.vagrant.main",
}

MOLECULE_VAGRANT_CONSTS = {
    "موليكول_فاجرانت_مودوليس_فاجرانت_دوكومينتاتيون": "molecule_vagrant.modules.vagrant.DOCUMENTATION",
    "موليكول_فاجرانت_مودوليس_فاجرانت_ريتورن": "molecule_vagrant.modules.vagrant.RETURN",
    "موليكول_فاجرانت_مودوليس_فاجرانت_فاجرانتفيل_تيمبلات": "molecule_vagrant.modules.vagrant.VAGRANTFILE_TEMPLATE",
    "موليكول_فاجرانت_مودوليس_فاجرانت_يكسامبليس": "molecule_vagrant.modules.vagrant.EXAMPLES",
}

IMPORT_MODULES = ['molecule_vagrant', 'molecule_vagrant.driver', 'molecule_vagrant.modules.vagrant']
IMPORT_CHECK = r"(?<![\w.])(?:molecule_vagrant)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLECULE_VAGRANT_HELP = [
    "# molecule_vagrant - مكتبة molecule_vagrant للغة APL",
]

_MOLECULE_VAGRANT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molecule_vagrant_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLECULE_VAGRANT_CONSTS:
        return MOLECULE_VAGRANT_CONSTS[word]
    if word in MOLECULE_VAGRANT_FUNCS:
        return MOLECULE_VAGRANT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLECULE_VAGRANT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLECULE_VAGRANT_TOKEN.sub(_molecule_vagrant_replace, text)
