# مكتبة dora_search للغة APL

مكتبة dora للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dora`.

## التثبيت

```
عمار مكتبة تحميل dora_search
```

أو من داخل مشروعك:

```apl
استورد dora
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dora`، فلازم تكون متسطبة:

```
pip install dora_search
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 111، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دورا_جريد_جريد_اكتيون` | `dora.grid.grid_action` | دالة |
| `دورا_جريد_شغّل_جريد` | `dora.grid.run_grid` | دالة |
| `دورا_جريد_شغّل_جريد_ارجس` | `dora.grid.RunGridArgs` | دالة |
| `دورا_جريد_مونيتور` | `dora.grid.monitor` | دالة |
| `دورا_جريد_نو_برينت` | `dora.grid.no_print` | دالة |
| `دورا_جيت_ساف_إلى_ابسولوت_مسار` | `dora.git_save.to_absolute_path` | دالة |
| `دورا_جيت_ساف_اسيجن_كلون` | `dora.git_save.assign_clone` | دالة |
| `دورا_جيت_ساف_تشيك_ريبو_كلين` | `dora.git_save.check_repo_clean` | دالة |
| `دورا_جيت_ساف_جلب_جديد_كلون` | `dora.git_save.get_new_clone` | دالة |
| `دورا_جيت_ساف_جلب_جيت_روت` | `dora.git_save.get_git_root` | دالة |
| `دورا_جيت_ساف_جلب_جيت_كوميت` | `dora.git_save.get_git_commit` | دالة |
| `دورا_جيت_ساف_شالو_كلون` | `dora.git_save.shallow_clone` | دالة |
| `دورا_جيت_ساف_شغّل_كوماند` | `dora.git_save.run_command` | دالة |
| `دورا_جيت_ساف_كوماند_خطأ` | `dora.git_save.CommandError` | دالة |
| `دورا_جيت_ساف_ينتير_كلون` | `dora.git_save.enter_clone` | دالة |
| `دورا_ديستريب_جلب_ديستريب_سبيك` | `dora.distrib.get_distrib_spec` | دالة |
| `دورا_ديستريب_ديستريب_سبيك` | `dora.distrib.DistribSpec` | دالة |
| `دورا_ديستريب_رانك` | `dora.distrib.rank` | دالة |
| `دورا_ديستريب_ضبط_ديستريب_ينف` | `dora.distrib.set_distrib_env` | دالة |
| `دورا_ديستريب_هل_ماستير` | `dora.distrib.is_master` | دالة |
| `دورا_ديستريب_ورلد_حجم` | `dora.distrib.world_size` | دالة |
| `دورا_ديستريب_ينيت` | `dora.distrib.init` | دالة |
| `دورا_سجل_بولد` | `dora.log.bold` | دالة |
| `دورا_سجل_ديسابل_تسجيل` | `dora.log.disable_logging` | دالة |
| `دورا_سجل_ريد` | `dora.log.red` | دالة |
| `دورا_سجل_سجل_بروجريس` | `dora.log.LogProgress` | دالة |
| `دورا_سجل_سجل_بروجريس_حدّث` | `dora.log.LogProgress.update` | دالة |
| `دورا_سجل_سيتوب_تسجيل` | `dora.log.setup_logging` | دالة |
| `دورا_سجل_سيمبل_سجل` | `dora.log.simple_log` | دالة |
| `دورا_سجل_فاتال` | `dora.log.fatal` | دالة |
| `دورا_شار_حمّل` | `dora.share.load` | دالة |
| `دورا_شار_فرّغ` | `dora.share.dump` | دالة |
| `دورا_شار_يكسبورت_اكتيون` | `dora.share.export_action` | دالة |
| `دورا_شار_يمبورت_اكتيون` | `dora.share.import_action` | دالة |
| `دورا_شغّل_تشيك_جوب_اند_امسح` | `dora.run.check_job_and_clear` | دالة |
| `دورا_شغّل_شغّل_اكتيون` | `dora.run.run_action` | دالة |
| `دورا_شيب_ريجيستير_بريمبتيون_كالاباك` | `dora.shep.register_preemption_callaback` | دالة |
| `دورا_شيب_شيب` | `dora.shep.Sheep` | دالة |
| `دورا_شيب_شيب_حالة` | `dora.shep.Sheep.state` | دالة |
| `دورا_شيب_شيب_هل_دون` | `dora.shep.Sheep.is_done` | دالة |
| `دورا_شيب_شيفيرد` | `dora.shep.Shepherd` | دالة |
| `دورا_شيب_شيفيرد_جلب_شيب_فروم_ارجف` | `dora.shep.Shepherd.get_sheep_from_argv` | دالة |
| `دورا_شيب_شيفيرد_جلب_شيب_فروم_جوب_يد` | `dora.shep.Shepherd.get_sheep_from_job_id` | دالة |
| `دورا_شيب_شيفيرد_جلب_شيب_فروم_سيج` | `dora.shep.Shepherd.get_sheep_from_sig` | دالة |
| `دورا_شيب_شيفيرد_جوب_اري` | `dora.shep.Shepherd.job_array` | دالة |
| `دورا_شيب_شيفيرد_حدّث` | `dora.shep.Shepherd.update` | دالة |
| `دورا_شيب_شيفيرد_كانسيل_كسول` | `dora.shep.Shepherd.cancel_lazy` | دالة |
| `دورا_شيب_شيفيرد_كوميت` | `dora.shep.Shepherd.commit` | دالة |
| `دورا_شيب_شيفيرد_ميب_سوبميت_كسول` | `dora.shep.Shepherd.maybe_submit_lazy` | دالة |
| `دورا_شيب_نو_سجل` | `dora.shep.no_log` | دالة |
| `دورا_كسب_XP` | `dora.xp.XP` | دالة |
| `دورا_كسب_XP_ينتير` | `dora.xp.XP.enter` | دالة |
| `دورا_كسب_جلب_كسب` | `dora.xp.get_xp` | دالة |
| `دورا_كسب_هل_كسب` | `dora.xp.is_xp` | دالة |
| `دورا_كونف_حدّث_فروم_ارجس` | `dora.conf.update_from_args` | دالة |
| `دورا_كونف_حدّث_فروم_هيدرا` | `dora.conf.update_from_hydra` | دالة |
| `دورا_كونف_دورا_إعداد` | `dora.conf.DoraConfig` | دالة |
| `دورا_كونف_دورا_إعداد_هل_يكسكلوديد` | `dora.conf.DoraConfig.is_excluded` | دالة |
| `دورا_كونف_سلورم_إعداد` | `dora.conf.SlurmConfig` | دالة |
| `دورا_كونف_سوبميت_روليس` | `dora.conf.SubmitRules` | دالة |
| `دورا_كونف_شيب_إعداد` | `dora.conf.ShepConfig` | دالة |
| `دورا_لاونتش_لاونتش_اكتيون` | `dora.launch.launch_action` | دالة |
| `دورا_لينك_لينك` | `dora.link.Link` | دالة |
| `دورا_لينك_لينك_بوش_ميتريكس` | `dora.link.Link.push_metrics` | دالة |
| `دورا_لينك_لينك_حدّث_هيستوري` | `dora.link.Link.update_history` | دالة |
| `دورا_لينك_لينك_حمّل` | `dora.link.Link.load` | دالة |
| `دورا_معلومات_معلومات_اكتيون` | `dora.info.info_action` | دالة |
| `دورا_مين_ارجبارس_مين` | `dora.main.ArgparseMain` | دالة |
| `دورا_مين_ارجبارس_مين_2` | `dora.main.argparse_main` | دالة |
| `دورا_مين_ارجبارس_مين_جلب_اسم_أجزاء` | `dora.main.ArgparseMain.get_name_parts` | دالة |
| `دورا_مين_ارجبارس_مين_جلب_سلورم_إعداد` | `dora.main.ArgparseMain.get_slurm_config` | دالة |
| `دورا_مين_ارجبارس_مين_جلب_كسب` | `dora.main.ArgparseMain.get_xp` | دالة |
| `دورا_مين_ارجبارس_مين_قيمة_إلى_ارجف` | `dora.main.ArgparseMain.value_to_argv` | دالة |
| `دورا_مين_جلب_مودول_اسم` | `dora.main.get_module_name` | دالة |
| `دورا_مين_ديكوراتيد_مين` | `dora.main.DecoratedMain` | دالة |
| `دورا_مين_ديكوراتيد_مين_جلب_ارجف_فروم_سيج` | `dora.main.DecoratedMain.get_argv_from_sig` | دالة |
| `دورا_مين_ديكوراتيد_مين_جلب_سلورم_إعداد` | `dora.main.DecoratedMain.get_slurm_config` | دالة |
| `دورا_مين_ديكوراتيد_مين_جلب_كسب` | `dora.main.DecoratedMain.get_xp` | دالة |
| `دورا_مين_ديكوراتيد_مين_جلب_كسب_فروم_سيج` | `dora.main.DecoratedMain.get_xp_from_sig` | دالة |
| `دورا_مين_ديكوراتيد_مين_جلب_كسب_هيستوري` | `dora.main.DecoratedMain.get_xp_history` | دالة |
| `دورا_مين_ديكوراتيد_مين_قيمة_إلى_ارجف` | `dora.main.DecoratedMain.value_to_argv` | دالة |
| `دورا_مين_ديكوراتيد_مين_ينيت_كسب` | `dora.main.DecoratedMain.init_xp` | دالة |
| `دورا_ناميس_ناميس_ميكسين` | `dora.names.NamesMixin` | دالة |
| `دورا_ناميس_ناميس_ميكسين_جلب_اسم` | `dora.names.NamesMixin.get_name` | دالة |
| `دورا_ناميس_ناميس_ميكسين_جلب_اسم_أجزاء` | `dora.names.NamesMixin.get_name_parts` | دالة |
| `دورا_ناميس_ناميس_ميكسين_جلب_ناميس` | `dora.names.NamesMixin.get_names` | دالة |
| `دورا_ناميس_ناميس_ميكسين_شورت_اسم_جزء` | `dora.names.NamesMixin.short_name_part` | دالة |
| `دورا_وتيلس_اكتب_اند_رينام` | `dora.utils.write_and_rename` | دالة |
| `دورا_وتيلس_تري_حمّل` | `dora.utils.try_load` | دالة |
| `دورا_وتيلس_جسونابل` | `dora.utils.jsonable` | دالة |
| `دورا_وتيلس_ريليابل_رمتري` | `dora.utils.reliable_rmtree` | دالة |
| `دورا_وتيلس_يمبورت_ور_فاتال` | `dora.utils.import_or_fatal` | دالة |
| `دورا_يكسبلور_بروسيس_استثناء` | `dora.explore.ProcessException` | دالة |
| `دورا_يكسبلور_لاونتشير` | `dora.explore.Launcher` | دالة |
| `دورا_يكسبلور_لاونتشير_بيند` | `dora.explore.Launcher.bind` | دالة |
| `دورا_يكسبلور_لاونتشير_بيند_2` | `dora.explore.Launcher.bind_` | دالة |
| `دورا_يكسبلور_لاونتشير_جوب_اري` | `dora.explore.Launcher.job_array` | دالة |
| `دورا_يكسبلور_لاونتشير_سلورم` | `dora.explore.Launcher.slurm` | دالة |
| `دورا_يكسبلور_لاونتشير_سلورم_2` | `dora.explore.Launcher.slurm_` | دالة |
| `دورا_يكسبلور_هيرد` | `dora.explore.Herd` | دالة |
| `دورا_يكسبلور_هيرد_أضف_شيب` | `dora.explore.Herd.add_sheep` | دالة |
| `دورا_يكسبلور_هيرد_كومبليت` | `dora.explore.Herd.complete` | دالة |
| `دورا_يكسبلور_يكسبلورير` | `dora.explore.Explorer` | دالة |
| `دورا_يكسبلور_يكسبلورير_بروسيس_شيب` | `dora.explore.Explorer.process_sheep` | دالة |
| `دورا_يكسبلور_يكسبلورير_بروسيس_هيستوري` | `dora.explore.Explorer.process_history` | دالة |
| `دورا_يكسبلور_يكسبلورير_جلب_جريد_ميتا` | `dora.explore.Explorer.get_grid_meta` | دالة |
| `دورا_يكسبلور_يكسبلورير_جلب_جريد_ميتريكس` | `dora.explore.Explorer.get_grid_metrics` | دالة |
| `دورا_يكسبلور_يكسبلورير_جلب_كولورس` | `dora.explore.Explorer.get_colors` | دالة |
| `دورا_يكسيكوتور_بدء_دب_وركيرس` | `dora.executor.start_ddp_workers` | دالة |
| `دورا_يكسيكوتور_تشيلدرين_ماناجير` | `dora.executor.ChildrenManager` | دالة |
| `دورا_يكسيكوتور_تشيلدرين_ماناجير_أضف` | `dora.executor.ChildrenManager.add` | دالة |
