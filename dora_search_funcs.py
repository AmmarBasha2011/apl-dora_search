"""مولّد تلقائياً — مكتبة dora_search لـ APL.

مكتبة dora للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dora، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DORA_SEARCH_FUNCS = {
    "دورا_جريد_جريد_اكتيون": "dora.grid.grid_action",
    "دورا_جريد_شغّل_جريد": "dora.grid.run_grid",
    "دورا_جريد_شغّل_جريد_ارجس": "dora.grid.RunGridArgs",
    "دورا_جريد_مونيتور": "dora.grid.monitor",
    "دورا_جريد_نو_برينت": "dora.grid.no_print",
    "دورا_جيت_ساف_إلى_ابسولوت_مسار": "dora.git_save.to_absolute_path",
    "دورا_جيت_ساف_اسيجن_كلون": "dora.git_save.assign_clone",
    "دورا_جيت_ساف_تشيك_ريبو_كلين": "dora.git_save.check_repo_clean",
    "دورا_جيت_ساف_جلب_جديد_كلون": "dora.git_save.get_new_clone",
    "دورا_جيت_ساف_جلب_جيت_روت": "dora.git_save.get_git_root",
    "دورا_جيت_ساف_جلب_جيت_كوميت": "dora.git_save.get_git_commit",
    "دورا_جيت_ساف_شالو_كلون": "dora.git_save.shallow_clone",
    "دورا_جيت_ساف_شغّل_كوماند": "dora.git_save.run_command",
    "دورا_جيت_ساف_كوماند_خطأ": "dora.git_save.CommandError",
    "دورا_جيت_ساف_ينتير_كلون": "dora.git_save.enter_clone",
    "دورا_ديستريب_جلب_ديستريب_سبيك": "dora.distrib.get_distrib_spec",
    "دورا_ديستريب_ديستريب_سبيك": "dora.distrib.DistribSpec",
    "دورا_ديستريب_رانك": "dora.distrib.rank",
    "دورا_ديستريب_ضبط_ديستريب_ينف": "dora.distrib.set_distrib_env",
    "دورا_ديستريب_هل_ماستير": "dora.distrib.is_master",
    "دورا_ديستريب_ورلد_حجم": "dora.distrib.world_size",
    "دورا_ديستريب_ينيت": "dora.distrib.init",
    "دورا_سجل_بولد": "dora.log.bold",
    "دورا_سجل_ديسابل_تسجيل": "dora.log.disable_logging",
    "دورا_سجل_ريد": "dora.log.red",
    "دورا_سجل_سجل_بروجريس": "dora.log.LogProgress",
    "دورا_سجل_سجل_بروجريس_حدّث": "dora.log.LogProgress.update",
    "دورا_سجل_سيتوب_تسجيل": "dora.log.setup_logging",
    "دورا_سجل_سيمبل_سجل": "dora.log.simple_log",
    "دورا_سجل_فاتال": "dora.log.fatal",
    "دورا_شار_حمّل": "dora.share.load",
    "دورا_شار_فرّغ": "dora.share.dump",
    "دورا_شار_يكسبورت_اكتيون": "dora.share.export_action",
    "دورا_شار_يمبورت_اكتيون": "dora.share.import_action",
    "دورا_شغّل_تشيك_جوب_اند_امسح": "dora.run.check_job_and_clear",
    "دورا_شغّل_شغّل_اكتيون": "dora.run.run_action",
    "دورا_شيب_ريجيستير_بريمبتيون_كالاباك": "dora.shep.register_preemption_callaback",
    "دورا_شيب_شيب": "dora.shep.Sheep",
    "دورا_شيب_شيب_حالة": "dora.shep.Sheep.state",
    "دورا_شيب_شيب_هل_دون": "dora.shep.Sheep.is_done",
    "دورا_شيب_شيفيرد": "dora.shep.Shepherd",
    "دورا_شيب_شيفيرد_جلب_شيب_فروم_ارجف": "dora.shep.Shepherd.get_sheep_from_argv",
    "دورا_شيب_شيفيرد_جلب_شيب_فروم_جوب_يد": "dora.shep.Shepherd.get_sheep_from_job_id",
    "دورا_شيب_شيفيرد_جلب_شيب_فروم_سيج": "dora.shep.Shepherd.get_sheep_from_sig",
    "دورا_شيب_شيفيرد_جوب_اري": "dora.shep.Shepherd.job_array",
    "دورا_شيب_شيفيرد_حدّث": "dora.shep.Shepherd.update",
    "دورا_شيب_شيفيرد_كانسيل_كسول": "dora.shep.Shepherd.cancel_lazy",
    "دورا_شيب_شيفيرد_كوميت": "dora.shep.Shepherd.commit",
    "دورا_شيب_شيفيرد_ميب_سوبميت_كسول": "dora.shep.Shepherd.maybe_submit_lazy",
    "دورا_شيب_نو_سجل": "dora.shep.no_log",
    "دورا_كسب_XP": "dora.xp.XP",
    "دورا_كسب_XP_ينتير": "dora.xp.XP.enter",
    "دورا_كسب_جلب_كسب": "dora.xp.get_xp",
    "دورا_كسب_هل_كسب": "dora.xp.is_xp",
    "دورا_كونف_حدّث_فروم_ارجس": "dora.conf.update_from_args",
    "دورا_كونف_حدّث_فروم_هيدرا": "dora.conf.update_from_hydra",
    "دورا_كونف_دورا_إعداد": "dora.conf.DoraConfig",
    "دورا_كونف_دورا_إعداد_هل_يكسكلوديد": "dora.conf.DoraConfig.is_excluded",
    "دورا_كونف_سلورم_إعداد": "dora.conf.SlurmConfig",
    "دورا_كونف_سوبميت_روليس": "dora.conf.SubmitRules",
    "دورا_كونف_شيب_إعداد": "dora.conf.ShepConfig",
    "دورا_لاونتش_لاونتش_اكتيون": "dora.launch.launch_action",
    "دورا_لينك_لينك": "dora.link.Link",
    "دورا_لينك_لينك_بوش_ميتريكس": "dora.link.Link.push_metrics",
    "دورا_لينك_لينك_حدّث_هيستوري": "dora.link.Link.update_history",
    "دورا_لينك_لينك_حمّل": "dora.link.Link.load",
    "دورا_معلومات_معلومات_اكتيون": "dora.info.info_action",
    "دورا_مين_ارجبارس_مين": "dora.main.ArgparseMain",
    "دورا_مين_ارجبارس_مين_2": "dora.main.argparse_main",
    "دورا_مين_ارجبارس_مين_جلب_اسم_أجزاء": "dora.main.ArgparseMain.get_name_parts",
    "دورا_مين_ارجبارس_مين_جلب_سلورم_إعداد": "dora.main.ArgparseMain.get_slurm_config",
    "دورا_مين_ارجبارس_مين_جلب_كسب": "dora.main.ArgparseMain.get_xp",
    "دورا_مين_ارجبارس_مين_قيمة_إلى_ارجف": "dora.main.ArgparseMain.value_to_argv",
    "دورا_مين_جلب_مودول_اسم": "dora.main.get_module_name",
    "دورا_مين_ديكوراتيد_مين": "dora.main.DecoratedMain",
    "دورا_مين_ديكوراتيد_مين_جلب_ارجف_فروم_سيج": "dora.main.DecoratedMain.get_argv_from_sig",
    "دورا_مين_ديكوراتيد_مين_جلب_سلورم_إعداد": "dora.main.DecoratedMain.get_slurm_config",
    "دورا_مين_ديكوراتيد_مين_جلب_كسب": "dora.main.DecoratedMain.get_xp",
    "دورا_مين_ديكوراتيد_مين_جلب_كسب_فروم_سيج": "dora.main.DecoratedMain.get_xp_from_sig",
    "دورا_مين_ديكوراتيد_مين_جلب_كسب_هيستوري": "dora.main.DecoratedMain.get_xp_history",
    "دورا_مين_ديكوراتيد_مين_قيمة_إلى_ارجف": "dora.main.DecoratedMain.value_to_argv",
    "دورا_مين_ديكوراتيد_مين_ينيت_كسب": "dora.main.DecoratedMain.init_xp",
    "دورا_ناميس_ناميس_ميكسين": "dora.names.NamesMixin",
    "دورا_ناميس_ناميس_ميكسين_جلب_اسم": "dora.names.NamesMixin.get_name",
    "دورا_ناميس_ناميس_ميكسين_جلب_اسم_أجزاء": "dora.names.NamesMixin.get_name_parts",
    "دورا_ناميس_ناميس_ميكسين_جلب_ناميس": "dora.names.NamesMixin.get_names",
    "دورا_ناميس_ناميس_ميكسين_شورت_اسم_جزء": "dora.names.NamesMixin.short_name_part",
    "دورا_وتيلس_اكتب_اند_رينام": "dora.utils.write_and_rename",
    "دورا_وتيلس_تري_حمّل": "dora.utils.try_load",
    "دورا_وتيلس_جسونابل": "dora.utils.jsonable",
    "دورا_وتيلس_ريليابل_رمتري": "dora.utils.reliable_rmtree",
    "دورا_وتيلس_يمبورت_ور_فاتال": "dora.utils.import_or_fatal",
    "دورا_يكسبلور_بروسيس_استثناء": "dora.explore.ProcessException",
    "دورا_يكسبلور_لاونتشير": "dora.explore.Launcher",
    "دورا_يكسبلور_لاونتشير_بيند": "dora.explore.Launcher.bind",
    "دورا_يكسبلور_لاونتشير_بيند_2": "dora.explore.Launcher.bind_",
    "دورا_يكسبلور_لاونتشير_جوب_اري": "dora.explore.Launcher.job_array",
    "دورا_يكسبلور_لاونتشير_سلورم": "dora.explore.Launcher.slurm",
    "دورا_يكسبلور_لاونتشير_سلورم_2": "dora.explore.Launcher.slurm_",
    "دورا_يكسبلور_هيرد": "dora.explore.Herd",
    "دورا_يكسبلور_هيرد_أضف_شيب": "dora.explore.Herd.add_sheep",
    "دورا_يكسبلور_هيرد_كومبليت": "dora.explore.Herd.complete",
    "دورا_يكسبلور_يكسبلورير": "dora.explore.Explorer",
    "دورا_يكسبلور_يكسبلورير_بروسيس_شيب": "dora.explore.Explorer.process_sheep",
    "دورا_يكسبلور_يكسبلورير_بروسيس_هيستوري": "dora.explore.Explorer.process_history",
    "دورا_يكسبلور_يكسبلورير_جلب_جريد_ميتا": "dora.explore.Explorer.get_grid_meta",
    "دورا_يكسبلور_يكسبلورير_جلب_جريد_ميتريكس": "dora.explore.Explorer.get_grid_metrics",
    "دورا_يكسبلور_يكسبلورير_جلب_كولورس": "dora.explore.Explorer.get_colors",
    "دورا_يكسيكوتور_بدء_دب_وركيرس": "dora.executor.start_ddp_workers",
    "دورا_يكسيكوتور_تشيلدرين_ماناجير": "dora.executor.ChildrenManager",
    "دورا_يكسيكوتور_تشيلدرين_ماناجير_أضف": "dora.executor.ChildrenManager.add",
}

DORA_SEARCH_CONSTS = {
}

IMPORT_MODULES = ['dora', 'dora.conf', 'dora.distrib', 'dora.executor', 'dora.explore', 'dora.git_save', 'dora.grid', 'dora.info', 'dora.launch', 'dora.link', 'dora.log', 'dora.main', 'dora.names', 'dora.run', 'dora.share', 'dora.shep', 'dora.utils', 'dora.xp']
IMPORT_CHECK = r"(?<![\w.])(?:dora)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DORA_SEARCH_HELP = [
    "# dora_search - مكتبة dora للغة APL",
]

_DORA_SEARCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dora_search_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DORA_SEARCH_CONSTS:
        return DORA_SEARCH_CONSTS[word]
    if word in DORA_SEARCH_FUNCS:
        return DORA_SEARCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DORA_SEARCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DORA_SEARCH_TOKEN.sub(_dora_search_replace, text)
