# مكتبة airflow_etl_config للغة APL

مكتبة airflow_config للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `airflow_config`.

## التثبيت

```
عمار مكتبة تحميل airflow_etl_config
```

أو من داخل مشروعك:

```apl
استورد airflow_config
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `airflow_config`، فلازم تكون متسطبة:

```
pip install airflow-etl-config
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 45، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يرفلو_إعداد_إنشاء_يتل_بيبيلين` | `airflow_config.create_etl_pipeline` | دالة |
| `يرفلو_إعداد_جلب_افيلابل_تيمبلاتيس` | `airflow_config.get_available_templates` | دالة |
| `يرفلو_إعداد_جينيراتور_يرفلو_إعداد_جينيراتور_ميكسين` | `airflow_config.generator.AirflowConfigGeneratorMixin` | دالة |
| `يرفلو_إعداد_جينيراتور_يرفلو_إعداد_جينيراتور_ميكسين_ساف` | `airflow_config.generator.AirflowConfigGeneratorMixin.save` | دالة |
| `يرفلو_إعداد_سكافولد_إنشاء_بروجيكت_ستروكتور` | `airflow_config.scaffold.create_project_structure` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد` | `airflow_config.core.AirflowConfig` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد_إنشاء_بيانات_بيبيلين` | `airflow_config.core.AirflowConfig.create_data_pipeline` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد_إنشاء_يتل_بيبيلين` | `airflow_config.core.AirflowConfig.create_etl_pipeline` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد_جلب_افيلابل_تيمبلاتيس` | `airflow_config.core.AirflowConfig.get_available_templates` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد_جلب_فاريابل` | `airflow_config.core.AirflowConfig.get_variable` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد_جلب_كونيكتيون_بارامس` | `airflow_config.core.AirflowConfig.get_connection_params` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد_فاريابل_يكسيستس` | `airflow_config.core.AirflowConfig.variable_exists` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد_فاليدات_سيكتيون` | `airflow_config.core.AirflowConfig.validate_section` | دالة |
| `يرفلو_إعداد_كور_يرفلو_إعداد_قائمة_فاريابليس` | `airflow_config.core.AirflowConfig.list_variables` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين` | `airflow_config.query.AirflowConfigQueryMixin` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_إعداد_سوماري` | `airflow_config.query.AirflowConfigQueryMixin.get_config_summary` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_ابي_إعداد` | `airflow_config.query.AirflowConfigQueryMixin.get_api_config` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_داتاباس_كونيكتيون` | `airflow_config.query.AirflowConfigQueryMixin.get_database_connection` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_داج_افتراضي_ارجس` | `airflow_config.query.AirflowConfigQueryMixin.get_dag_default_args` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_سمتب_إعداد` | `airflow_config.query.AirflowConfigQueryMixin.get_smtp_config` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_فاريابليس_حسب_بريفيكس` | `airflow_config.query.AirflowConfigQueryMixin.get_variables_by_prefix` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_فيتور_أعلام` | `airflow_config.query.AirflowConfigQueryMixin.get_feature_flags` | دالة |
| `يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_فاليدات_ريكويريد_فاريابليس` | `airflow_config.query.AirflowConfigQueryMixin.validate_required_variables` | دالة |
| `يرفلو_إعداد_وتيلس_تيمبلات_جينيراتور` | `airflow_config.utils.TemplateGenerator` | دالة |
| `يرفلو_إعداد_وتيلس_تيمبلات_جينيراتور_إنشاء_إعداد` | `airflow_config.utils.TemplateGenerator.create_config` | دالة |
| `يرفلو_إعداد_وتيلس_تيمبلات_جينيراتور_جلب_افيلابل_تيمبلاتيس` | `airflow_config.utils.TemplateGenerator.get_available_templates` | دالة |
| `يرفلو_إعداد_وتيلس_تيمبلات_جينيراتور_ضبط_ستراتيجي` | `airflow_config.utils.TemplateGenerator.set_strategy` | دالة |
| `يرفلو_إعداد_وتيلس_تيمبلات_ستراتيجي` | `airflow_config.utils.TemplateStrategy` | دالة |
| `يرفلو_إعداد_وتيلس_تيمبلات_ستراتيجي_جلب_افيلابل_تيمبلاتيس` | `airflow_config.utils.TemplateStrategy.get_available_templates` | دالة |
| `يرفلو_إعداد_وتيلس_تيمبلات_ستراتيجي_جينيرات_سيكتيون` | `airflow_config.utils.TemplateStrategy.generate_section` | دالة |
| `يرفلو_إعداد_وتيلس_داتاباس_تيمبلات_ستراتيجي` | `airflow_config.utils.DatabaseTemplateStrategy` | دالة |
| `يرفلو_إعداد_وتيلس_داتاباس_تيمبلات_ستراتيجي_جلب_افيلابل_تيمبلاتيس` | `airflow_config.utils.DatabaseTemplateStrategy.get_available_templates` | دالة |
| `يرفلو_إعداد_وتيلس_داتاباس_تيمبلات_ستراتيجي_جينيرات_سيكتيون` | `airflow_config.utils.DatabaseTemplateStrategy.generate_section` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_إعداد_ملف_خطأ` | `airflow_config.exceptions.ConfigFileError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_تيمبلات_جينيراتيون_خطأ` | `airflow_config.exceptions.TemplateGenerationError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_تيمبلات_نوت_فاوند_خطأ` | `airflow_config.exceptions.TemplateNotFoundError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_ديبيندينسي_خطأ` | `airflow_config.exceptions.DependencyError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_سيكوريتي_خطأ` | `airflow_config.exceptions.SecurityError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_فاريابل_فاليداتيون_خطأ` | `airflow_config.exceptions.VariableValidationError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_فاريابل_نوت_فاوند_خطأ` | `airflow_config.exceptions.VariableNotFoundError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_فاريابل_نوع_خطأ` | `airflow_config.exceptions.VariableTypeError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_كونفيجوراتيون_خطأ` | `airflow_config.exceptions.ConfigurationError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_ملف_اكتب_خطأ` | `airflow_config.exceptions.FileWriteError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_يرفلو_إعداد_خطأ` | `airflow_config.exceptions.AirflowConfigError` | دالة |
| `يرفلو_إعداد_يكسيبتيونس_ينفاليد_تيمبلات_خطأ` | `airflow_config.exceptions.InvalidTemplateError` | دالة |
