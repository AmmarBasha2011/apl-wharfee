"""مولّد تلقائياً — مكتبة wharfee لـ APL.

مكتبة wharfee للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wharfee، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHARFEE_FUNCS = {
    "وهارفي_إعداد_اقرأ_إعداد": "wharfee.config.read_config",
    "وهارفي_إعداد_اكتب_افتراضي_إعداد": "wharfee.config.write_default_config",
    "وهارفي_تولبار_إنشاء_تولبار_هاندلير": "wharfee.toolbar.create_toolbar_handler",
    "وهارفي_خيار_كوماند_خيار": "wharfee.option.CommandOption",
    "وهارفي_خيار_كوماند_خيار_جلب_اسم": "wharfee.option.CommandOption.get_name",
    "وهارفي_خيار_كوماند_خيار_هل_طابق": "wharfee.option.CommandOption.is_match",
    "وهارفي_خيار_كوماند_خيار_هل_نوع_تاجيد": "wharfee.option.CommandOption.is_type_tagged",
    "وهارفي_خيار_كوماند_خيار_هل_نوع_تشويك": "wharfee.option.CommandOption.is_type_choice",
    "وهارفي_خيار_كوماند_خيار_هل_نوع_ديرنام": "wharfee.option.CommandOption.is_type_dirname",
    "وهارفي_خيار_كوماند_خيار_هل_نوع_رونينج": "wharfee.option.CommandOption.is_type_running",
    "وهارفي_خيار_كوماند_خيار_هل_نوع_فولوم": "wharfee.option.CommandOption.is_type_volume",
    "وهارفي_خيار_كوماند_خيار_هل_نوع_فيليباث": "wharfee.option.CommandOption.is_type_filepath",
    "وهارفي_خيار_كوماند_خيار_هل_نوع_كونتينير": "wharfee.option.CommandOption.is_type_container",
    "وهارفي_خيار_كوماند_خيار_هل_نوع_يماج": "wharfee.option.CommandOption.is_type_image",
    "وهارفي_خيارات_الويد_ارجس": "wharfee.options.allowed_args",
    "وهارفي_خيارات_بارس_كوماند_خيارات": "wharfee.options.parse_command_options",
    "وهارفي_خيارات_جد_خيار": "wharfee.options.find_option",
    "وهارفي_خيارات_فورمات_كوماند_سطر": "wharfee.options.format_command_line",
    "وهارفي_خيارات_فورمات_كوماند_هيلب": "wharfee.options.format_command_help",
    "وهارفي_خيارات_قسّم_كوماند_اند_ارجس": "wharfee.options.split_command_and_args",
    "وهارفي_خيارات_كل_خيار_ناميس": "wharfee.options.all_option_names",
    "وهارفي_خيارات_كل_خيارات": "wharfee.options.all_options",
    "وهارفي_خيارات_كل_سوبورتيد": "wharfee.options.all_supported",
    "وهارفي_خيارات_وبت_بارسير": "wharfee.options.OptParser",
    "وهارفي_خيارات_وبت_بارسير_اسيرت_خيار_فورمات": "wharfee.options.OptParser.assert_option_format",
    "وهارفي_خيارات_وبت_بارسير_خطأ": "wharfee.options.OptParser.error",
    "وهارفي_ديكوراتورس_يف_استثناء_ريتورن": "wharfee.decorators.if_exception_return",
    "وهارفي_ستيل_ستيل_فاكتوري": "wharfee.style.style_factory",
    "وهارفي_فورماتير_اوتبوت_تدفق": "wharfee.formatter.output_stream",
    "وهارفي_فورماتير_تدفق_فورماتير": "wharfee.formatter.StreamFormatter",
    "وهارفي_فورماتير_تدفق_فورماتير_اوتبوت": "wharfee.formatter.StreamFormatter.output",
    "وهارفي_فورماتير_ترونكات_روس": "wharfee.formatter.truncate_rows",
    "وهارفي_فورماتير_جسون_تدفق_دومبير": "wharfee.formatter.JsonStreamDumper",
    "وهارفي_فورماتير_جسون_تدفق_دومبير_اوتبوت": "wharfee.formatter.JsonStreamDumper.output",
    "وهارفي_فورماتير_جسون_تدفق_دومبير_كولوريز": "wharfee.formatter.JsonStreamDumper.colorize",
    "وهارفي_فورماتير_جسون_تدفق_فورماتير": "wharfee.formatter.JsonStreamFormatter",
    "وهارفي_فورماتير_جسون_تدفق_فورماتير_اوتبوت": "wharfee.formatter.JsonStreamFormatter.output",
    "وهارفي_فورماتير_جسون_تدفق_فورماتير_شو_بروجريس_سطر": "wharfee.formatter.JsonStreamFormatter.show_progress_line",
    "وهارفي_فورماتير_جسون_تدفق_فورماتير_شو_بروجريس_نهاية": "wharfee.formatter.JsonStreamFormatter.show_progress_end",
    "وهارفي_فورماتير_جسون_تدفق_فورماتير_شو_سطر": "wharfee.formatter.JsonStreamFormatter.show_line",
    "وهارفي_فورماتير_جسون_تدفق_فورماتير_هل_بروجريس": "wharfee.formatter.JsonStreamFormatter.is_progress",
    "وهارفي_فورماتير_سطّح_روس": "wharfee.formatter.flatten_rows",
    "وهارفي_فورماتير_سطّح_قائمة": "wharfee.formatter.flatten_list",
    "وهارفي_فورماتير_سطّح_قاموس": "wharfee.formatter.flatten_dict",
    "وهارفي_فورماتير_صفّي_بس": "wharfee.formatter.filter_ps",
    "وهارفي_فورماتير_صفّي_فولوم_لس": "wharfee.formatter.filter_volume_ls",
    "وهارفي_فورماتير_صفّي_قاموس": "wharfee.formatter.filter_dict",
    "وهارفي_فورماتير_فورمات_بورت_أسطر": "wharfee.formatter.format_port_lines",
    "وهارفي_فورماتير_فورمات_بورتس": "wharfee.formatter.format_ports",
    "وهارفي_فورماتير_فورمات_بيانات": "wharfee.formatter.format_data",
    "وهارفي_فورماتير_فورمات_توب": "wharfee.formatter.format_top",
    "وهارفي_فورماتير_فورمات_ستروكت": "wharfee.formatter.format_struct",
    "وهارفي_فورماتير_هل_بلين_قائمة": "wharfee.formatter.is_plain_list",
    "وهارفي_فورماتير_هل_بلين_ليستس": "wharfee.formatter.is_plain_lists",
    "وهارفي_كلينت_دوكير_بيرميسيون_استثناء": "wharfee.client.DockerPermissionException",
    "وهارفي_كلينت_دوكير_سل_استثناء": "wharfee.client.DockerSslException",
    "وهارفي_كلينت_دوكير_كلينت": "wharfee.client.DockerClient",
    "وهارفي_كلينت_دوكير_كلينت_إنشاء": "wharfee.client.DockerClient.create",
    "وهارفي_كلينت_دوكير_كلينت_إيقاف": "wharfee.client.DockerClient.stop",
    "وهارفي_كلينت_دوكير_كلينت_اتاتش": "wharfee.client.DockerClient.attach",
    "وهارفي_كلينت_دوكير_كلينت_استدعاء_يكستيرنال_كلي": "wharfee.client.DockerClient.call_external_cli",
    "وهارفي_كلينت_دوكير_كلينت_باوس": "wharfee.client.DockerClient.pause",
    "وهارفي_كلينت_دوكير_كلينت_بدء": "wharfee.client.DockerClient.start",
    "وهارفي_كلينت_دوكير_كلينت_بورت": "wharfee.client.DockerClient.port",
    "وهارفي_كلينت_دوكير_كلينت_بوش": "wharfee.client.DockerClient.push",
    "وهارفي_كلينت_دوكير_كلينت_بول": "wharfee.client.DockerClient.pull",
    "وهارفي_كلينت_دوكير_كلينت_بويلد": "wharfee.client.DockerClient.build",
    "وهارفي_كلينت_دوكير_كلينت_تاج": "wharfee.client.DockerClient.tag",
    "وهارفي_كلينت_دوكير_كلينت_توب": "wharfee.client.DockerClient.top",
    "وهارفي_كلينت_دوكير_كلينت_ديبوج": "wharfee.client.DockerClient.debug",
    "وهارفي_كلينت_دوكير_كلينت_رم": "wharfee.client.DockerClient.rm",
    "وهارفي_كلينت_دوكير_كلينت_رمي": "wharfee.client.DockerClient.rmi",
    "وهارفي_كلينت_دوكير_كلينت_ريستارت": "wharfee.client.DockerClient.restart",
    "وهارفي_كلينت_دوكير_كلينت_رينام": "wharfee.client.DockerClient.rename",
    "وهارفي_كلينت_دوكير_كلينت_سيرتش": "wharfee.client.DockerClient.search",
    "وهارفي_كلينت_دوكير_كلينت_شغّل": "wharfee.client.DockerClient.run",
    "وهارفي_كلينت_دوكير_كلينت_شيل": "wharfee.client.DockerClient.shell",
    "وهارفي_كلينت_دوكير_كلينت_عرض": "wharfee.client.DockerClient.view",
    "وهارفي_كلينت_دوكير_كلينت_فولوم_إنشاء": "wharfee.client.DockerClient.volume_create",
    "وهارفي_كلينت_دوكير_كلينت_فولوم_رم": "wharfee.client.DockerClient.volume_rm",
    "وهارفي_كلينت_دوكير_كلينت_فولوم_لس": "wharfee.client.DockerClient.volume_ls",
    "وهارفي_كلينت_دوكير_كلينت_فولوم_ينسبيكت": "wharfee.client.DockerClient.volume_inspect",
    "وهارفي_كلينت_دوكير_كلينت_فيرسيون": "wharfee.client.DockerClient.version",
    "وهارفي_كلينت_دوكير_كلينت_كونتينيرس": "wharfee.client.DockerClient.containers",
    "وهارفي_كلينت_دوكير_كلينت_كيل": "wharfee.client.DockerClient.kill",
    "وهارفي_كلينت_دوكير_كلينت_لوجس": "wharfee.client.DockerClient.logs",
    "وهارفي_كلينت_دوكير_كلينت_لوجين": "wharfee.client.DockerClient.login",
    "وهارفي_كلينت_دوكير_كلينت_معلومات": "wharfee.client.DockerClient.info",
    "وهارفي_كلينت_دوكير_كلينت_نوت_يمبليمينتيد": "wharfee.client.DockerClient.not_implemented",
    "وهارفي_كلينت_دوكير_كلينت_هاندل_ينبوت": "wharfee.client.DockerClient.handle_input",
    "وهارفي_كلينت_دوكير_كلينت_هيلب": "wharfee.client.DockerClient.help",
    "وهارفي_كلينت_دوكير_كلينت_ونباوس": "wharfee.client.DockerClient.unpause",
    "وهارفي_كلينت_دوكير_كلينت_يكسيكوت": "wharfee.client.DockerClient.execute",
    "وهارفي_كلينت_دوكير_كلينت_يماجيس": "wharfee.client.DockerClient.images",
    "وهارفي_كلينت_دوكير_كلينت_ينسبيكت": "wharfee.client.DockerClient.inspect",
    "وهارفي_كلينت_دوكير_مهلة_استثناء": "wharfee.client.DockerTimeoutException",
    "وهارفي_كومبليتير_دوكير_كومبليتير": "wharfee.completer.DockerCompleter",
    "وهارفي_كومبليتير_دوكير_كومبليتير_آخر_توكين": "wharfee.completer.DockerCompleter.last_token",
    "وهارفي_كومبليتير_دوكير_كومبليتير_أول_توكين": "wharfee.completer.DockerCompleter.first_token",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جد_ديريكتوري_مطابقات": "wharfee.completer.DockerCompleter.find_directory_matches",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جد_ديكتيوناري_مطابقات": "wharfee.completer.DockerCompleter.find_dictionary_matches",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جد_فيليباث_مطابقات": "wharfee.completer.DockerCompleter.find_filepath_matches",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جد_كوليكتيون_مطابقات": "wharfee.completer.DockerCompleter.find_collection_matches",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جد_كوماند_مطابقات": "wharfee.completer.DockerCompleter.find_command_matches",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جد_مطابقات": "wharfee.completer.DockerCompleter.find_matches",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جلب_توكينس": "wharfee.completer.DockerCompleter.get_tokens",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جلب_فوزي_طابق": "wharfee.completer.DockerCompleter.get_fuzzy_match",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جلب_كومبليتيونس": "wharfee.completer.DockerCompleter.get_completions",
    "وهارفي_كومبليتير_دوكير_كومبليتير_جلب_لونج_خيارات": "wharfee.completer.DockerCompleter.get_long_options",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ساف_قسّم": "wharfee.completer.DockerCompleter.safe_split",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_تاجيد": "wharfee.completer.DockerCompleter.set_tagged",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_رونينج": "wharfee.completer.DockerCompleter.set_running",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_فوزي_طابق": "wharfee.completer.DockerCompleter.set_fuzzy_match",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_فولوميس": "wharfee.completer.DockerCompleter.set_volumes",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_كونتينيرس": "wharfee.completer.DockerCompleter.set_containers",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_لونج_خيارات": "wharfee.completer.DockerCompleter.set_long_options",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_يماجيس": "wharfee.completer.DockerCompleter.set_images",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_ينابليد": "wharfee.completer.DockerCompleter.set_enabled",
    "وهارفي_كومبليتير_دوكير_كومبليتير_ين_كوتيد_نص": "wharfee.completer.DockerCompleter.in_quoted_string",
    "وهارفي_لوجير_إنشاء_لوجير": "wharfee.logger.create_logger",
    "وهارفي_ليكسير_كوماند_ليكسير": "wharfee.lexer.CommandLexer",
    "وهارفي_مفاتيح_جلب_مفتاح_بيندينجس": "wharfee.keys.get_key_bindings",
    "وهارفي_مين_وهارفي_كلي": "wharfee.main.WharfeeCli",
    "وهارفي_مين_وهارفي_كلي_اقرأ_كونفيجوراتيون": "wharfee.main.WharfeeCli.read_configuration",
    "وهارفي_مين_وهارفي_كلي_اكتب_إعداد_ملف": "wharfee.main.WharfeeCli.write_config_file",
    "وهارفي_مين_وهارفي_كلي_امسح": "wharfee.main.WharfeeCli.clear",
    "وهارفي_مين_وهارفي_كلي_جلب_باكاج_مسار": "wharfee.main.WharfeeCli.get_package_path",
    "وهارفي_مين_وهارفي_كلي_جلب_فوزي_طابق": "wharfee.main.WharfeeCli.get_fuzzy_match",
    "وهارفي_مين_وهارفي_كلي_جلب_لونج_خيارات": "wharfee.main.WharfeeCli.get_long_options",
    "وهارفي_مين_وهارفي_كلي_ريفريش_كومبليتيونس": "wharfee.main.WharfeeCli.refresh_completions",
    "وهارفي_مين_وهارفي_كلي_ريفريش_كومبليتيونس_فورك": "wharfee.main.WharfeeCli.refresh_completions_force",
    "وهارفي_مين_وهارفي_كلي_ريفيرت_ليس_وبتس": "wharfee.main.WharfeeCli.revert_less_opts",
    "وهارفي_مين_وهارفي_كلي_شغّل_كلي": "wharfee.main.WharfeeCli.run_cli",
    "وهارفي_مين_وهارفي_كلي_ضبط_فوزي_طابق": "wharfee.main.WharfeeCli.set_fuzzy_match",
    "وهارفي_مين_وهارفي_كلي_ضبط_كومبليتير_خيارات": "wharfee.main.WharfeeCli.set_completer_options",
    "وهارفي_مين_وهارفي_كلي_ضبط_لونج_خيارات": "wharfee.main.WharfeeCli.set_long_options",
    "وهارفي_مين_وهارفي_كلي_ضبط_ليس_وبتس": "wharfee.main.WharfeeCli.set_less_opts",
    "وهارفي_هيلبيرس_بارس_بورت_بيندينجس": "wharfee.helpers.parse_port_bindings",
    "وهارفي_هيلبيرس_بارس_فولوم_بيندينجس": "wharfee.helpers.parse_volume_bindings",
    "وهارفي_هيلبيرس_بارس_كف_اس_قاموس": "wharfee.helpers.parse_kv_as_dict",
    "وهارفي_هيلبيرس_بارس_مسار": "wharfee.helpers.parse_path",
    "وهارفي_هيلبيرس_بارس_يكسبوسيد_بورتس": "wharfee.helpers.parse_exposed_ports",
    "وهارفي_هيلبيرس_حجم_ملف": "wharfee.helpers.filesize",
    "وهارفي_هيلبيرس_قائمة_دير": "wharfee.helpers.list_dir",
    "وهارفي_هيلبيرس_كومبليت_مسار": "wharfee.helpers.complete_path",
    "وهارفي_وتيلس_شليكس_أول_توكين": "wharfee.utils.shlex_first_token",
    "وهارفي_وتيلس_شليكس_قسّم": "wharfee.utils.shlex_split",
}

WHARFEE_CONSTS = {
    "وهارفي_خيار_كوماند_خيار_TYPE_IMAGE": "wharfee.option.CommandOption.TYPE_IMAGE",
    "وهارفي_خيار_كوماند_خيار_TYPE_IMAGE_TAG": "wharfee.option.CommandOption.TYPE_IMAGE_TAG",
    "وهارفي_خيار_كوماند_خيار_TYPE_IMAGE_تاجيد": "wharfee.option.CommandOption.TYPE_IMAGE_TAGGED",
    "وهارفي_خيار_كوماند_خيار_TYPE_PORT_RANGE": "wharfee.option.CommandOption.TYPE_PORT_RANGE",
    "وهارفي_خيار_كوماند_خيار_TYPE_PORT_بيندينج": "wharfee.option.CommandOption.TYPE_PORT_BINDING",
    "وهارفي_خيار_كوماند_خيار_TYPE_بولين": "wharfee.option.CommandOption.TYPE_BOOLEAN",
    "وهارفي_خيار_كوماند_خيار_TYPE_تشويك": "wharfee.option.CommandOption.TYPE_CHOICE",
    "وهارفي_خيار_كوماند_خيار_TYPE_ديرباث": "wharfee.option.CommandOption.TYPE_DIRPATH",
    "وهارفي_خيار_كوماند_خيار_TYPE_فولوم": "wharfee.option.CommandOption.TYPE_VOLUME",
    "وهارفي_خيار_كوماند_خيار_TYPE_فيليباث": "wharfee.option.CommandOption.TYPE_FILEPATH",
    "وهارفي_خيار_كوماند_خيار_TYPE_كوماند": "wharfee.option.CommandOption.TYPE_COMMAND",
    "وهارفي_خيار_كوماند_خيار_TYPE_كوماند_ARG": "wharfee.option.CommandOption.TYPE_COMMAND_ARG",
    "وهارفي_خيار_كوماند_خيار_TYPE_كونتينير": "wharfee.option.CommandOption.TYPE_CONTAINER",
    "وهارفي_خيار_كوماند_خيار_TYPE_كونتينير_RUN": "wharfee.option.CommandOption.TYPE_CONTAINER_RUN",
    "وهارفي_خيار_كوماند_خيار_TYPE_كيفالوي": "wharfee.option.CommandOption.TYPE_KEYVALUE",
    "وهارفي_خيار_كوماند_خيار_TYPE_نص": "wharfee.option.CommandOption.TYPE_STRING",
    "وهارفي_خيار_كوماند_خيار_TYPE_نوميريك": "wharfee.option.CommandOption.TYPE_NUMERIC",
    "وهارفي_خيار_كوماند_خيار_TYPE_وبجيكت": "wharfee.option.CommandOption.TYPE_OBJECT",
}

IMPORT_MODULES = ['wharfee', 'wharfee.client', 'wharfee.completer', 'wharfee.config', 'wharfee.decorators', 'wharfee.formatter', 'wharfee.helpers', 'wharfee.keys', 'wharfee.lexer', 'wharfee.logger', 'wharfee.main', 'wharfee.option', 'wharfee.options', 'wharfee.style', 'wharfee.toolbar', 'wharfee.utils']
IMPORT_CHECK = r"(?<![\w.])(?:wharfee)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHARFEE_HELP = [
    "# wharfee - مكتبة wharfee للغة APL",
]

_WHARFEE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wharfee_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHARFEE_CONSTS:
        return WHARFEE_CONSTS[word]
    if word in WHARFEE_FUNCS:
        return WHARFEE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHARFEE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHARFEE_TOKEN.sub(_wharfee_replace, text)
