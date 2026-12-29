Last updated: 2026-12-08

# مكتبة wharfee للغة APL

مكتبة wharfee للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wharfee`.

## التثبيت

```
عمار مكتبة تحميل wharfee
```

أو من داخل مشروعك:

```apl
استورد wharfee
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wharfee`، فلازم تكون متسطبة:

```
pip install wharfee
```

## الكلمات اللي بتضيفها

**165 عنصراً عربياً** (الدوال: 147، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وهارفي_إعداد_اقرأ_إعداد` | `wharfee.config.read_config` | دالة |
| `وهارفي_إعداد_اكتب_افتراضي_إعداد` | `wharfee.config.write_default_config` | دالة |
| `وهارفي_تولبار_إنشاء_تولبار_هاندلير` | `wharfee.toolbar.create_toolbar_handler` | دالة |
| `وهارفي_خيار_كوماند_خيار` | `wharfee.option.CommandOption` | دالة |
| `وهارفي_خيار_كوماند_خيار_جلب_اسم` | `wharfee.option.CommandOption.get_name` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_طابق` | `wharfee.option.CommandOption.is_match` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_نوع_تاجيد` | `wharfee.option.CommandOption.is_type_tagged` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_نوع_تشويك` | `wharfee.option.CommandOption.is_type_choice` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_نوع_ديرنام` | `wharfee.option.CommandOption.is_type_dirname` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_نوع_رونينج` | `wharfee.option.CommandOption.is_type_running` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_نوع_فولوم` | `wharfee.option.CommandOption.is_type_volume` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_نوع_فيليباث` | `wharfee.option.CommandOption.is_type_filepath` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_نوع_كونتينير` | `wharfee.option.CommandOption.is_type_container` | دالة |
| `وهارفي_خيار_كوماند_خيار_هل_نوع_يماج` | `wharfee.option.CommandOption.is_type_image` | دالة |
| `وهارفي_خيارات_الويد_ارجس` | `wharfee.options.allowed_args` | دالة |
| `وهارفي_خيارات_بارس_كوماند_خيارات` | `wharfee.options.parse_command_options` | دالة |
| `وهارفي_خيارات_جد_خيار` | `wharfee.options.find_option` | دالة |
| `وهارفي_خيارات_فورمات_كوماند_سطر` | `wharfee.options.format_command_line` | دالة |
| `وهارفي_خيارات_فورمات_كوماند_هيلب` | `wharfee.options.format_command_help` | دالة |
| `وهارفي_خيارات_قسّم_كوماند_اند_ارجس` | `wharfee.options.split_command_and_args` | دالة |
| `وهارفي_خيارات_كل_خيار_ناميس` | `wharfee.options.all_option_names` | دالة |
| `وهارفي_خيارات_كل_خيارات` | `wharfee.options.all_options` | دالة |
| `وهارفي_خيارات_كل_سوبورتيد` | `wharfee.options.all_supported` | دالة |
| `وهارفي_خيارات_وبت_بارسير` | `wharfee.options.OptParser` | دالة |
| `وهارفي_خيارات_وبت_بارسير_اسيرت_خيار_فورمات` | `wharfee.options.OptParser.assert_option_format` | دالة |
| `وهارفي_خيارات_وبت_بارسير_خطأ` | `wharfee.options.OptParser.error` | دالة |
| `وهارفي_ديكوراتورس_يف_استثناء_ريتورن` | `wharfee.decorators.if_exception_return` | دالة |
| `وهارفي_ستيل_ستيل_فاكتوري` | `wharfee.style.style_factory` | دالة |
| `وهارفي_فورماتير_اوتبوت_تدفق` | `wharfee.formatter.output_stream` | دالة |
| `وهارفي_فورماتير_تدفق_فورماتير` | `wharfee.formatter.StreamFormatter` | دالة |
| `وهارفي_فورماتير_تدفق_فورماتير_اوتبوت` | `wharfee.formatter.StreamFormatter.output` | دالة |
| `وهارفي_فورماتير_ترونكات_روس` | `wharfee.formatter.truncate_rows` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_دومبير` | `wharfee.formatter.JsonStreamDumper` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_دومبير_اوتبوت` | `wharfee.formatter.JsonStreamDumper.output` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_دومبير_كولوريز` | `wharfee.formatter.JsonStreamDumper.colorize` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_فورماتير` | `wharfee.formatter.JsonStreamFormatter` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_فورماتير_اوتبوت` | `wharfee.formatter.JsonStreamFormatter.output` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_فورماتير_شو_بروجريس_سطر` | `wharfee.formatter.JsonStreamFormatter.show_progress_line` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_فورماتير_شو_بروجريس_نهاية` | `wharfee.formatter.JsonStreamFormatter.show_progress_end` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_فورماتير_شو_سطر` | `wharfee.formatter.JsonStreamFormatter.show_line` | دالة |
| `وهارفي_فورماتير_جسون_تدفق_فورماتير_هل_بروجريس` | `wharfee.formatter.JsonStreamFormatter.is_progress` | دالة |
| `وهارفي_فورماتير_سطّح_روس` | `wharfee.formatter.flatten_rows` | دالة |
| `وهارفي_فورماتير_سطّح_قائمة` | `wharfee.formatter.flatten_list` | دالة |
| `وهارفي_فورماتير_سطّح_قاموس` | `wharfee.formatter.flatten_dict` | دالة |
| `وهارفي_فورماتير_صفّي_بس` | `wharfee.formatter.filter_ps` | دالة |
| `وهارفي_فورماتير_صفّي_فولوم_لس` | `wharfee.formatter.filter_volume_ls` | دالة |
| `وهارفي_فورماتير_صفّي_قاموس` | `wharfee.formatter.filter_dict` | دالة |
| `وهارفي_فورماتير_فورمات_بورت_أسطر` | `wharfee.formatter.format_port_lines` | دالة |
| `وهارفي_فورماتير_فورمات_بورتس` | `wharfee.formatter.format_ports` | دالة |
| `وهارفي_فورماتير_فورمات_بيانات` | `wharfee.formatter.format_data` | دالة |
| `وهارفي_فورماتير_فورمات_توب` | `wharfee.formatter.format_top` | دالة |
| `وهارفي_فورماتير_فورمات_ستروكت` | `wharfee.formatter.format_struct` | دالة |
| `وهارفي_فورماتير_هل_بلين_قائمة` | `wharfee.formatter.is_plain_list` | دالة |
| `وهارفي_فورماتير_هل_بلين_ليستس` | `wharfee.formatter.is_plain_lists` | دالة |
| `وهارفي_كلينت_دوكير_بيرميسيون_استثناء` | `wharfee.client.DockerPermissionException` | دالة |
| `وهارفي_كلينت_دوكير_سل_استثناء` | `wharfee.client.DockerSslException` | دالة |
| `وهارفي_كلينت_دوكير_كلينت` | `wharfee.client.DockerClient` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_إنشاء` | `wharfee.client.DockerClient.create` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_إيقاف` | `wharfee.client.DockerClient.stop` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_اتاتش` | `wharfee.client.DockerClient.attach` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_استدعاء_يكستيرنال_كلي` | `wharfee.client.DockerClient.call_external_cli` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_باوس` | `wharfee.client.DockerClient.pause` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_بدء` | `wharfee.client.DockerClient.start` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_بورت` | `wharfee.client.DockerClient.port` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_بوش` | `wharfee.client.DockerClient.push` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_بول` | `wharfee.client.DockerClient.pull` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_بويلد` | `wharfee.client.DockerClient.build` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_تاج` | `wharfee.client.DockerClient.tag` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_توب` | `wharfee.client.DockerClient.top` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_ديبوج` | `wharfee.client.DockerClient.debug` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_رم` | `wharfee.client.DockerClient.rm` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_رمي` | `wharfee.client.DockerClient.rmi` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_ريستارت` | `wharfee.client.DockerClient.restart` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_رينام` | `wharfee.client.DockerClient.rename` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_سيرتش` | `wharfee.client.DockerClient.search` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_شغّل` | `wharfee.client.DockerClient.run` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_شيل` | `wharfee.client.DockerClient.shell` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_عرض` | `wharfee.client.DockerClient.view` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_فولوم_إنشاء` | `wharfee.client.DockerClient.volume_create` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_فولوم_رم` | `wharfee.client.DockerClient.volume_rm` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_فولوم_لس` | `wharfee.client.DockerClient.volume_ls` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_فولوم_ينسبيكت` | `wharfee.client.DockerClient.volume_inspect` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_فيرسيون` | `wharfee.client.DockerClient.version` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_كونتينيرس` | `wharfee.client.DockerClient.containers` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_كيل` | `wharfee.client.DockerClient.kill` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_لوجس` | `wharfee.client.DockerClient.logs` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_لوجين` | `wharfee.client.DockerClient.login` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_معلومات` | `wharfee.client.DockerClient.info` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_نوت_يمبليمينتيد` | `wharfee.client.DockerClient.not_implemented` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_هاندل_ينبوت` | `wharfee.client.DockerClient.handle_input` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_هيلب` | `wharfee.client.DockerClient.help` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_ونباوس` | `wharfee.client.DockerClient.unpause` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_يكسيكوت` | `wharfee.client.DockerClient.execute` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_يماجيس` | `wharfee.client.DockerClient.images` | دالة |
| `وهارفي_كلينت_دوكير_كلينت_ينسبيكت` | `wharfee.client.DockerClient.inspect` | دالة |
| `وهارفي_كلينت_دوكير_مهلة_استثناء` | `wharfee.client.DockerTimeoutException` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير` | `wharfee.completer.DockerCompleter` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_آخر_توكين` | `wharfee.completer.DockerCompleter.last_token` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_أول_توكين` | `wharfee.completer.DockerCompleter.first_token` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جد_ديريكتوري_مطابقات` | `wharfee.completer.DockerCompleter.find_directory_matches` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جد_ديكتيوناري_مطابقات` | `wharfee.completer.DockerCompleter.find_dictionary_matches` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جد_فيليباث_مطابقات` | `wharfee.completer.DockerCompleter.find_filepath_matches` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جد_كوليكتيون_مطابقات` | `wharfee.completer.DockerCompleter.find_collection_matches` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جد_كوماند_مطابقات` | `wharfee.completer.DockerCompleter.find_command_matches` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جد_مطابقات` | `wharfee.completer.DockerCompleter.find_matches` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جلب_توكينس` | `wharfee.completer.DockerCompleter.get_tokens` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جلب_فوزي_طابق` | `wharfee.completer.DockerCompleter.get_fuzzy_match` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جلب_كومبليتيونس` | `wharfee.completer.DockerCompleter.get_completions` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_جلب_لونج_خيارات` | `wharfee.completer.DockerCompleter.get_long_options` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ساف_قسّم` | `wharfee.completer.DockerCompleter.safe_split` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_تاجيد` | `wharfee.completer.DockerCompleter.set_tagged` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_رونينج` | `wharfee.completer.DockerCompleter.set_running` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_فوزي_طابق` | `wharfee.completer.DockerCompleter.set_fuzzy_match` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_فولوميس` | `wharfee.completer.DockerCompleter.set_volumes` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_كونتينيرس` | `wharfee.completer.DockerCompleter.set_containers` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_لونج_خيارات` | `wharfee.completer.DockerCompleter.set_long_options` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_يماجيس` | `wharfee.completer.DockerCompleter.set_images` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ضبط_ينابليد` | `wharfee.completer.DockerCompleter.set_enabled` | دالة |
| `وهارفي_كومبليتير_دوكير_كومبليتير_ين_كوتيد_نص` | `wharfee.completer.DockerCompleter.in_quoted_string` | دالة |
| `وهارفي_لوجير_إنشاء_لوجير` | `wharfee.logger.create_logger` | دالة |
| `وهارفي_ليكسير_كوماند_ليكسير` | `wharfee.lexer.CommandLexer` | دالة |
| `وهارفي_مفاتيح_جلب_مفتاح_بيندينجس` | `wharfee.keys.get_key_bindings` | دالة |
| `وهارفي_مين_وهارفي_كلي` | `wharfee.main.WharfeeCli` | دالة |
| `وهارفي_مين_وهارفي_كلي_اقرأ_كونفيجوراتيون` | `wharfee.main.WharfeeCli.read_configuration` | دالة |
| `وهارفي_مين_وهارفي_كلي_اكتب_إعداد_ملف` | `wharfee.main.WharfeeCli.write_config_file` | دالة |
| `وهارفي_مين_وهارفي_كلي_امسح` | `wharfee.main.WharfeeCli.clear` | دالة |
| `وهارفي_مين_وهارفي_كلي_جلب_باكاج_مسار` | `wharfee.main.WharfeeCli.get_package_path` | دالة |
| `وهارفي_مين_وهارفي_كلي_جلب_فوزي_طابق` | `wharfee.main.WharfeeCli.get_fuzzy_match` | دالة |
| `وهارفي_مين_وهارفي_كلي_جلب_لونج_خيارات` | `wharfee.main.WharfeeCli.get_long_options` | دالة |
| `وهارفي_مين_وهارفي_كلي_ريفريش_كومبليتيونس` | `wharfee.main.WharfeeCli.refresh_completions` | دالة |
| `وهارفي_مين_وهارفي_كلي_ريفريش_كومبليتيونس_فورك` | `wharfee.main.WharfeeCli.refresh_completions_force` | دالة |
| `وهارفي_مين_وهارفي_كلي_ريفيرت_ليس_وبتس` | `wharfee.main.WharfeeCli.revert_less_opts` | دالة |
| `وهارفي_مين_وهارفي_كلي_شغّل_كلي` | `wharfee.main.WharfeeCli.run_cli` | دالة |
| `وهارفي_مين_وهارفي_كلي_ضبط_فوزي_طابق` | `wharfee.main.WharfeeCli.set_fuzzy_match` | دالة |
| `وهارفي_مين_وهارفي_كلي_ضبط_كومبليتير_خيارات` | `wharfee.main.WharfeeCli.set_completer_options` | دالة |
| `وهارفي_مين_وهارفي_كلي_ضبط_لونج_خيارات` | `wharfee.main.WharfeeCli.set_long_options` | دالة |
| `وهارفي_مين_وهارفي_كلي_ضبط_ليس_وبتس` | `wharfee.main.WharfeeCli.set_less_opts` | دالة |
| `وهارفي_هيلبيرس_بارس_بورت_بيندينجس` | `wharfee.helpers.parse_port_bindings` | دالة |
| `وهارفي_هيلبيرس_بارس_فولوم_بيندينجس` | `wharfee.helpers.parse_volume_bindings` | دالة |
| `وهارفي_هيلبيرس_بارس_كف_اس_قاموس` | `wharfee.helpers.parse_kv_as_dict` | دالة |
| `وهارفي_هيلبيرس_بارس_مسار` | `wharfee.helpers.parse_path` | دالة |
| `وهارفي_هيلبيرس_بارس_يكسبوسيد_بورتس` | `wharfee.helpers.parse_exposed_ports` | دالة |
| `وهارفي_هيلبيرس_حجم_ملف` | `wharfee.helpers.filesize` | دالة |
| `وهارفي_هيلبيرس_قائمة_دير` | `wharfee.helpers.list_dir` | دالة |
| `وهارفي_هيلبيرس_كومبليت_مسار` | `wharfee.helpers.complete_path` | دالة |
| `وهارفي_وتيلس_شليكس_أول_توكين` | `wharfee.utils.shlex_first_token` | دالة |
| `وهارفي_وتيلس_شليكس_قسّم` | `wharfee.utils.shlex_split` | دالة |
| `وهارفي_خيار_كوماند_خيار_TYPE_IMAGE` | `wharfee.option.CommandOption.TYPE_IMAGE` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_IMAGE_TAG` | `wharfee.option.CommandOption.TYPE_IMAGE_TAG` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_IMAGE_تاجيد` | `wharfee.option.CommandOption.TYPE_IMAGE_TAGGED` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_PORT_RANGE` | `wharfee.option.CommandOption.TYPE_PORT_RANGE` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_PORT_بيندينج` | `wharfee.option.CommandOption.TYPE_PORT_BINDING` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_بولين` | `wharfee.option.CommandOption.TYPE_BOOLEAN` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_تشويك` | `wharfee.option.CommandOption.TYPE_CHOICE` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_ديرباث` | `wharfee.option.CommandOption.TYPE_DIRPATH` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_فولوم` | `wharfee.option.CommandOption.TYPE_VOLUME` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_فيليباث` | `wharfee.option.CommandOption.TYPE_FILEPATH` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_كوماند` | `wharfee.option.CommandOption.TYPE_COMMAND` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_كوماند_ARG` | `wharfee.option.CommandOption.TYPE_COMMAND_ARG` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_كونتينير` | `wharfee.option.CommandOption.TYPE_CONTAINER` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_كونتينير_RUN` | `wharfee.option.CommandOption.TYPE_CONTAINER_RUN` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_كيفالوي` | `wharfee.option.CommandOption.TYPE_KEYVALUE` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_نص` | `wharfee.option.CommandOption.TYPE_STRING` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_نوميريك` | `wharfee.option.CommandOption.TYPE_NUMERIC` | ثابت |
| `وهارفي_خيار_كوماند_خيار_TYPE_وبجيكت` | `wharfee.option.CommandOption.TYPE_OBJECT` | ثابت |
