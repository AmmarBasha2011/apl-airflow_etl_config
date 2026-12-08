"""مولّد تلقائياً — مكتبة airflow_etl_config لـ APL.

مكتبة airflow_config للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية airflow_config، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIRFLOW_ETL_CONFIG_FUNCS = {
    "يرفلو_إعداد_إنشاء_يتل_بيبيلين": "airflow_config.create_etl_pipeline",
    "يرفلو_إعداد_جلب_افيلابل_تيمبلاتيس": "airflow_config.get_available_templates",
    "يرفلو_إعداد_جينيراتور_يرفلو_إعداد_جينيراتور_ميكسين": "airflow_config.generator.AirflowConfigGeneratorMixin",
    "يرفلو_إعداد_جينيراتور_يرفلو_إعداد_جينيراتور_ميكسين_ساف": "airflow_config.generator.AirflowConfigGeneratorMixin.save",
    "يرفلو_إعداد_سكافولد_إنشاء_بروجيكت_ستروكتور": "airflow_config.scaffold.create_project_structure",
    "يرفلو_إعداد_كور_يرفلو_إعداد": "airflow_config.core.AirflowConfig",
    "يرفلو_إعداد_كور_يرفلو_إعداد_إنشاء_بيانات_بيبيلين": "airflow_config.core.AirflowConfig.create_data_pipeline",
    "يرفلو_إعداد_كور_يرفلو_إعداد_إنشاء_يتل_بيبيلين": "airflow_config.core.AirflowConfig.create_etl_pipeline",
    "يرفلو_إعداد_كور_يرفلو_إعداد_جلب_افيلابل_تيمبلاتيس": "airflow_config.core.AirflowConfig.get_available_templates",
    "يرفلو_إعداد_كور_يرفلو_إعداد_جلب_فاريابل": "airflow_config.core.AirflowConfig.get_variable",
    "يرفلو_إعداد_كور_يرفلو_إعداد_جلب_كونيكتيون_بارامس": "airflow_config.core.AirflowConfig.get_connection_params",
    "يرفلو_إعداد_كور_يرفلو_إعداد_فاريابل_يكسيستس": "airflow_config.core.AirflowConfig.variable_exists",
    "يرفلو_إعداد_كور_يرفلو_إعداد_فاليدات_سيكتيون": "airflow_config.core.AirflowConfig.validate_section",
    "يرفلو_إعداد_كور_يرفلو_إعداد_قائمة_فاريابليس": "airflow_config.core.AirflowConfig.list_variables",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين": "airflow_config.query.AirflowConfigQueryMixin",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_إعداد_سوماري": "airflow_config.query.AirflowConfigQueryMixin.get_config_summary",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_ابي_إعداد": "airflow_config.query.AirflowConfigQueryMixin.get_api_config",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_داتاباس_كونيكتيون": "airflow_config.query.AirflowConfigQueryMixin.get_database_connection",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_داج_افتراضي_ارجس": "airflow_config.query.AirflowConfigQueryMixin.get_dag_default_args",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_سمتب_إعداد": "airflow_config.query.AirflowConfigQueryMixin.get_smtp_config",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_فاريابليس_حسب_بريفيكس": "airflow_config.query.AirflowConfigQueryMixin.get_variables_by_prefix",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_جلب_فيتور_أعلام": "airflow_config.query.AirflowConfigQueryMixin.get_feature_flags",
    "يرفلو_إعداد_كويري_يرفلو_إعداد_كويري_ميكسين_فاليدات_ريكويريد_فاريابليس": "airflow_config.query.AirflowConfigQueryMixin.validate_required_variables",
    "يرفلو_إعداد_وتيلس_تيمبلات_جينيراتور": "airflow_config.utils.TemplateGenerator",
    "يرفلو_إعداد_وتيلس_تيمبلات_جينيراتور_إنشاء_إعداد": "airflow_config.utils.TemplateGenerator.create_config",
    "يرفلو_إعداد_وتيلس_تيمبلات_جينيراتور_جلب_افيلابل_تيمبلاتيس": "airflow_config.utils.TemplateGenerator.get_available_templates",
    "يرفلو_إعداد_وتيلس_تيمبلات_جينيراتور_ضبط_ستراتيجي": "airflow_config.utils.TemplateGenerator.set_strategy",
    "يرفلو_إعداد_وتيلس_تيمبلات_ستراتيجي": "airflow_config.utils.TemplateStrategy",
    "يرفلو_إعداد_وتيلس_تيمبلات_ستراتيجي_جلب_افيلابل_تيمبلاتيس": "airflow_config.utils.TemplateStrategy.get_available_templates",
    "يرفلو_إعداد_وتيلس_تيمبلات_ستراتيجي_جينيرات_سيكتيون": "airflow_config.utils.TemplateStrategy.generate_section",
    "يرفلو_إعداد_وتيلس_داتاباس_تيمبلات_ستراتيجي": "airflow_config.utils.DatabaseTemplateStrategy",
    "يرفلو_إعداد_وتيلس_داتاباس_تيمبلات_ستراتيجي_جلب_افيلابل_تيمبلاتيس": "airflow_config.utils.DatabaseTemplateStrategy.get_available_templates",
    "يرفلو_إعداد_وتيلس_داتاباس_تيمبلات_ستراتيجي_جينيرات_سيكتيون": "airflow_config.utils.DatabaseTemplateStrategy.generate_section",
    "يرفلو_إعداد_يكسيبتيونس_إعداد_ملف_خطأ": "airflow_config.exceptions.ConfigFileError",
    "يرفلو_إعداد_يكسيبتيونس_تيمبلات_جينيراتيون_خطأ": "airflow_config.exceptions.TemplateGenerationError",
    "يرفلو_إعداد_يكسيبتيونس_تيمبلات_نوت_فاوند_خطأ": "airflow_config.exceptions.TemplateNotFoundError",
    "يرفلو_إعداد_يكسيبتيونس_ديبيندينسي_خطأ": "airflow_config.exceptions.DependencyError",
    "يرفلو_إعداد_يكسيبتيونس_سيكوريتي_خطأ": "airflow_config.exceptions.SecurityError",
    "يرفلو_إعداد_يكسيبتيونس_فاريابل_فاليداتيون_خطأ": "airflow_config.exceptions.VariableValidationError",
    "يرفلو_إعداد_يكسيبتيونس_فاريابل_نوت_فاوند_خطأ": "airflow_config.exceptions.VariableNotFoundError",
    "يرفلو_إعداد_يكسيبتيونس_فاريابل_نوع_خطأ": "airflow_config.exceptions.VariableTypeError",
    "يرفلو_إعداد_يكسيبتيونس_كونفيجوراتيون_خطأ": "airflow_config.exceptions.ConfigurationError",
    "يرفلو_إعداد_يكسيبتيونس_ملف_اكتب_خطأ": "airflow_config.exceptions.FileWriteError",
    "يرفلو_إعداد_يكسيبتيونس_يرفلو_إعداد_خطأ": "airflow_config.exceptions.AirflowConfigError",
    "يرفلو_إعداد_يكسيبتيونس_ينفاليد_تيمبلات_خطأ": "airflow_config.exceptions.InvalidTemplateError",
}

AIRFLOW_ETL_CONFIG_CONSTS = {
}

IMPORT_MODULES = ['airflow_config', 'airflow_config.core', 'airflow_config.exceptions', 'airflow_config.generator', 'airflow_config.query', 'airflow_config.scaffold', 'airflow_config.utils']
IMPORT_CHECK = r"(?<![\w.])(?:airflow_config)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIRFLOW_ETL_CONFIG_HELP = [
    "# airflow_etl_config - مكتبة airflow_config للغة APL",
]

_AIRFLOW_ETL_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _airflow_etl_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIRFLOW_ETL_CONFIG_CONSTS:
        return AIRFLOW_ETL_CONFIG_CONSTS[word]
    if word in AIRFLOW_ETL_CONFIG_FUNCS:
        return AIRFLOW_ETL_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIRFLOW_ETL_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIRFLOW_ETL_CONFIG_TOKEN.sub(_airflow_etl_config_replace, text)
