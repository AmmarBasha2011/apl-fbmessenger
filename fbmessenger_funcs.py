"""مولّد تلقائياً — مكتبة fbmessenger لـ APL.

مكتبة fbmessenger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fbmessenger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FBMESSENGER_FUNCS = {
    "فبميسينجير_أساس_ميسينجير": "fbmessenger.BaseMessenger",
    "فبميسينجير_أساس_ميسينجير_أضف_وهيتيليستيد_دومينس": "fbmessenger.BaseMessenger.add_whitelisted_domains",
    "فبميسينجير_أساس_ميسينجير_احذف_جلب_ستارتيد": "fbmessenger.BaseMessenger.delete_get_started",
    "فبميسينجير_أساس_ميسينجير_احذف_وهيتيليستيد_دومينس": "fbmessenger.BaseMessenger.remove_whitelisted_domains",
    "فبميسينجير_أساس_ميسينجير_اقرأ": "fbmessenger.BaseMessenger.read",
    "فبميسينجير_أساس_ميسينجير_اكاونت_لينكينج": "fbmessenger.BaseMessenger.account_linking",
    "فبميسينجير_أساس_ميسينجير_بوستباك": "fbmessenger.BaseMessenger.postback",
    "فبميسينجير_أساس_ميسينجير_جلب_وسير": "fbmessenger.BaseMessenger.get_user",
    "فبميسينجير_أساس_ميسينجير_جلب_وسير_يد": "fbmessenger.BaseMessenger.get_user_id",
    "فبميسينجير_أساس_ميسينجير_ديليفيري": "fbmessenger.BaseMessenger.delivery",
    "فبميسينجير_أساس_ميسينجير_سوبسكريب_اب_إلى_باج": "fbmessenger.BaseMessenger.subscribe_app_to_page",
    "فبميسينجير_أساس_ميسينجير_سيند": "fbmessenger.BaseMessenger.send",
    "فبميسينجير_أساس_ميسينجير_سيند_اكتيون": "fbmessenger.BaseMessenger.send_action",
    "فبميسينجير_أساس_ميسينجير_ضبط_ميسينجير_بروفيل": "fbmessenger.BaseMessenger.set_messenger_profile",
    "فبميسينجير_أساس_ميسينجير_لينك_اكاونت": "fbmessenger.BaseMessenger.link_account",
    "فبميسينجير_أساس_ميسينجير_ميساج": "fbmessenger.BaseMessenger.message",
    "فبميسينجير_أساس_ميسينجير_هاندل": "fbmessenger.BaseMessenger.handle",
    "فبميسينجير_أساس_ميسينجير_وبتين": "fbmessenger.BaseMessenger.optin",
    "فبميسينجير_أساس_ميسينجير_وبلود_اتاتشمينت": "fbmessenger.BaseMessenger.upload_attachment",
    "فبميسينجير_أساس_ميسينجير_ونلينك_اكاونت": "fbmessenger.BaseMessenger.unlink_account",
    "فبميسينجير_اتاتشمينتس_أساس_اتاتشمينت": "fbmessenger.attachments.BaseAttachment",
    "فبميسينجير_اتاتشمينتس_أساس_اتاتشمينت_إلى_قاموس": "fbmessenger.attachments.BaseAttachment.to_dict",
    "فبميسينجير_اتاتشمينتس_اوديو": "fbmessenger.attachments.Audio",
    "فبميسينجير_اتاتشمينتس_فيديو": "fbmessenger.attachments.Video",
    "فبميسينجير_اتاتشمينتس_ملف": "fbmessenger.attachments.File",
    "فبميسينجير_اتاتشمينتس_يماج": "fbmessenger.attachments.Image",
    "فبميسينجير_تيمبلاتيس_أساس_تيمبلات": "fbmessenger.templates.BaseTemplate",
    "فبميسينجير_تيمبلاتيس_أساس_تيمبلات_إلى_قاموس": "fbmessenger.templates.BaseTemplate.to_dict",
    "فبميسينجير_تيمبلاتيس_بوتون_تيمبلات": "fbmessenger.templates.ButtonTemplate",
    "فبميسينجير_تيمبلاتيس_بوتون_تيمبلات_إلى_قاموس": "fbmessenger.templates.ButtonTemplate.to_dict",
    "فبميسينجير_تيمبلاتيس_بوتون_ميكسين": "fbmessenger.templates.ButtonMixin",
    "فبميسينجير_تيمبلاتيس_بوتون_ميكسين_إلى_قاموس": "fbmessenger.templates.ButtonMixin.to_dict",
    "فبميسينجير_تيمبلاتيس_جينيريك_تيمبلات": "fbmessenger.templates.GenericTemplate",
    "فبميسينجير_تيمبلاتيس_جينيريك_تيمبلات_إلى_قاموس": "fbmessenger.templates.GenericTemplate.to_dict",
    "فبميسينجير_تيمبلاتيس_ريسيبت_تيمبلات": "fbmessenger.templates.ReceiptTemplate",
    "فبميسينجير_تيمبلاتيس_ريسيبت_تيمبلات_إلى_قاموس": "fbmessenger.templates.ReceiptTemplate.to_dict",
    "فبميسينجير_تيمبلاتيس_شارابل_ميكسين": "fbmessenger.templates.SharableMixin",
    "فبميسينجير_تيمبلاتيس_شارابل_ميكسين_إلى_قاموس": "fbmessenger.templates.SharableMixin.to_dict",
    "فبميسينجير_تيمبلاتيس_قائمة_تيمبلات": "fbmessenger.templates.ListTemplate",
    "فبميسينجير_تيمبلاتيس_قائمة_تيمبلات_إلى_قاموس": "fbmessenger.templates.ListTemplate.to_dict",
    "فبميسينجير_تيمبلاتيس_ميديا_تيمبلات": "fbmessenger.templates.MediaTemplate",
    "فبميسينجير_تيمبلاتيس_ميديا_تيمبلات_إلى_قاموس": "fbmessenger.templates.MediaTemplate.to_dict",
    "فبميسينجير_تيمبلاتيس_يليمينت_ميكسين": "fbmessenger.templates.ElementMixin",
    "فبميسينجير_تيمبلاتيس_يليمينت_ميكسين_إلى_قاموس": "fbmessenger.templates.ElementMixin.to_dict",
    "فبميسينجير_ثريد_سيتينجس_بيرسيستينت_مينو": "fbmessenger.thread_settings.PersistentMenu",
    "فبميسينجير_ثريد_سيتينجس_بيرسيستينت_مينو_إلى_قاموس": "fbmessenger.thread_settings.PersistentMenu.to_dict",
    "فبميسينجير_ثريد_سيتينجس_بيرسيستينت_مينو_عنصر": "fbmessenger.thread_settings.PersistentMenuItem",
    "فبميسينجير_ثريد_سيتينجس_بيرسيستينت_مينو_عنصر_إلى_قاموس": "fbmessenger.thread_settings.PersistentMenuItem.to_dict",
    "فبميسينجير_ثريد_سيتينجس_جريتينج_نص": "fbmessenger.thread_settings.GreetingText",
    "فبميسينجير_ثريد_سيتينجس_جريتينج_نص_إلى_قاموس": "fbmessenger.thread_settings.GreetingText.to_dict",
    "فبميسينجير_ثريد_سيتينجس_جلب_ستارتيد_بوتون": "fbmessenger.thread_settings.GetStartedButton",
    "فبميسينجير_ثريد_سيتينجس_جلب_ستارتيد_بوتون_إلى_قاموس": "fbmessenger.thread_settings.GetStartedButton.to_dict",
    "فبميسينجير_ثريد_سيتينجس_ميسينجير_بروفيل": "fbmessenger.thread_settings.MessengerProfile",
    "فبميسينجير_ثريد_سيتينجس_ميسينجير_بروفيل_إلى_قاموس": "fbmessenger.thread_settings.MessengerProfile.to_dict",
    "فبميسينجير_سيندير_اكتيونس_سيندير_اكتيون": "fbmessenger.sender_actions.SenderAction",
    "فبميسينجير_سيندير_اكتيونس_سيندير_اكتيون_إلى_قاموس": "fbmessenger.sender_actions.SenderAction.to_dict",
    "فبميسينجير_كويك_ريبليس_كويك_ريبلي": "fbmessenger.quick_replies.QuickReply",
    "فبميسينجير_كويك_ريبليس_كويك_ريبلي_إلى_قاموس": "fbmessenger.quick_replies.QuickReply.to_dict",
    "فبميسينجير_كويك_ريبليس_كويك_ريبليس": "fbmessenger.quick_replies.QuickReplies",
    "فبميسينجير_كويك_ريبليس_كويك_ريبليس_إلى_قاموس": "fbmessenger.quick_replies.QuickReplies.to_dict",
    "فبميسينجير_ميسينجير_كلينت": "fbmessenger.MessengerClient",
    "فبميسينجير_ميسينجير_كلينت_احذف_بيرسيستينت_مينو": "fbmessenger.MessengerClient.delete_persistent_menu",
    "فبميسينجير_ميسينجير_كلينت_احذف_جلب_ستارتيد": "fbmessenger.MessengerClient.delete_get_started",
    "فبميسينجير_ميسينجير_كلينت_احذف_وهيتيليستيد_دومينس": "fbmessenger.MessengerClient.remove_whitelisted_domains",
    "فبميسينجير_ميسينجير_كلينت_جلب_وسير_بيانات": "fbmessenger.MessengerClient.get_user_data",
    "فبميسينجير_ميسينجير_كلينت_جينيرات_ابسيكريت_بروف": "fbmessenger.MessengerClient.generate_appsecret_proof",
    "فبميسينجير_ميسينجير_كلينت_حدّث_وهيتيليستيد_دومينس": "fbmessenger.MessengerClient.update_whitelisted_domains",
    "فبميسينجير_ميسينجير_كلينت_سوبسكريب_اب_إلى_باج": "fbmessenger.MessengerClient.subscribe_app_to_page",
    "فبميسينجير_ميسينجير_كلينت_سيند": "fbmessenger.MessengerClient.send",
    "فبميسينجير_ميسينجير_كلينت_سيند_اكتيون": "fbmessenger.MessengerClient.send_action",
    "فبميسينجير_ميسينجير_كلينت_ضبط_ميسينجير_بروفيل": "fbmessenger.MessengerClient.set_messenger_profile",
    "فبميسينجير_ميسينجير_كلينت_لينك_اكاونت": "fbmessenger.MessengerClient.link_account",
    "فبميسينجير_ميسينجير_كلينت_وبلود_اتاتشمينت": "fbmessenger.MessengerClient.upload_attachment",
    "فبميسينجير_ميسينجير_كلينت_ونلينك_اكاونت": "fbmessenger.MessengerClient.unlink_account",
    "فبميسينجير_يليمينتس_ادجوستمينت": "fbmessenger.elements.Adjustment",
    "فبميسينجير_يليمينتس_ادجوستمينت_إلى_قاموس": "fbmessenger.elements.Adjustment.to_dict",
    "فبميسينجير_يليمينتس_ادريس": "fbmessenger.elements.Address",
    "فبميسينجير_يليمينتس_ادريس_إلى_قاموس": "fbmessenger.elements.Address.to_dict",
    "فبميسينجير_يليمينتس_بوتون": "fbmessenger.elements.Button",
    "فبميسينجير_يليمينتس_بوتون_إلى_قاموس": "fbmessenger.elements.Button.to_dict",
    "فبميسينجير_يليمينتس_ديناميك_نص": "fbmessenger.elements.DynamicText",
    "فبميسينجير_يليمينتس_ديناميك_نص_إلى_قاموس": "fbmessenger.elements.DynamicText.to_dict",
    "فبميسينجير_يليمينتس_سوماري": "fbmessenger.elements.Summary",
    "فبميسينجير_يليمينتس_سوماري_إلى_قاموس": "fbmessenger.elements.Summary.to_dict",
    "فبميسينجير_يليمينتس_نص": "fbmessenger.elements.Text",
    "فبميسينجير_يليمينتس_نص_إلى_قاموس": "fbmessenger.elements.Text.to_dict",
    "فبميسينجير_يليمينتس_يليمينت": "fbmessenger.elements.Element",
    "فبميسينجير_يليمينتس_يليمينت_إلى_قاموس": "fbmessenger.elements.Element.to_dict",
}

FBMESSENGER_CONSTS = {
    "فبميسينجير_افتراضي_API_فيرسيون": "fbmessenger.DEFAULT_API_VERSION",
    "فبميسينجير_تيمبلاتيس_أساس_تيمبلات_تيمبلات_TYPE": "fbmessenger.templates.BaseTemplate.TEMPLATE_TYPE",
    "فبميسينجير_تيمبلاتيس_بوتون_تيمبلات_MAX_بوتونس": "fbmessenger.templates.ButtonTemplate.MAX_BUTTONS",
    "فبميسينجير_تيمبلاتيس_بوتون_تيمبلات_MIN_بوتونس": "fbmessenger.templates.ButtonTemplate.MIN_BUTTONS",
    "فبميسينجير_تيمبلاتيس_بوتون_تيمبلات_تيمبلات_TYPE": "fbmessenger.templates.ButtonTemplate.TEMPLATE_TYPE",
    "فبميسينجير_تيمبلاتيس_بوتون_ميكسين_MAX_بوتونس": "fbmessenger.templates.ButtonMixin.MAX_BUTTONS",
    "فبميسينجير_تيمبلاتيس_بوتون_ميكسين_MIN_بوتونس": "fbmessenger.templates.ButtonMixin.MIN_BUTTONS",
    "فبميسينجير_تيمبلاتيس_جينيريك_تيمبلات_MAX_يليمينتس": "fbmessenger.templates.GenericTemplate.MAX_ELEMENTS",
    "فبميسينجير_تيمبلاتيس_جينيريك_تيمبلات_MIN_يليمينتس": "fbmessenger.templates.GenericTemplate.MIN_ELEMENTS",
    "فبميسينجير_تيمبلاتيس_جينيريك_تيمبلات_تيمبلات_TYPE": "fbmessenger.templates.GenericTemplate.TEMPLATE_TYPE",
    "فبميسينجير_تيمبلاتيس_ريسيبت_تيمبلات_MAX_يليمينتس": "fbmessenger.templates.ReceiptTemplate.MAX_ELEMENTS",
    "فبميسينجير_تيمبلاتيس_ريسيبت_تيمبلات_MIN_يليمينتس": "fbmessenger.templates.ReceiptTemplate.MIN_ELEMENTS",
    "فبميسينجير_تيمبلاتيس_ريسيبت_تيمبلات_تيمبلات_TYPE": "fbmessenger.templates.ReceiptTemplate.TEMPLATE_TYPE",
    "فبميسينجير_تيمبلاتيس_قائمة_تيمبلات_MAX_بوتونس": "fbmessenger.templates.ListTemplate.MAX_BUTTONS",
    "فبميسينجير_تيمبلاتيس_قائمة_تيمبلات_MAX_يليمينتس": "fbmessenger.templates.ListTemplate.MAX_ELEMENTS",
    "فبميسينجير_تيمبلاتيس_قائمة_تيمبلات_MIN_بوتونس": "fbmessenger.templates.ListTemplate.MIN_BUTTONS",
    "فبميسينجير_تيمبلاتيس_قائمة_تيمبلات_MIN_يليمينتس": "fbmessenger.templates.ListTemplate.MIN_ELEMENTS",
    "فبميسينجير_تيمبلاتيس_قائمة_تيمبلات_تيمبلات_TYPE": "fbmessenger.templates.ListTemplate.TEMPLATE_TYPE",
    "فبميسينجير_تيمبلاتيس_ميديا_تيمبلات_تيمبلات_TYPE": "fbmessenger.templates.MediaTemplate.TEMPLATE_TYPE",
    "فبميسينجير_تيمبلاتيس_يليمينت_ميكسين_MAX_يليمينتس": "fbmessenger.templates.ElementMixin.MAX_ELEMENTS",
    "فبميسينجير_تيمبلاتيس_يليمينت_ميكسين_MIN_يليمينتس": "fbmessenger.templates.ElementMixin.MIN_ELEMENTS",
    "فبميسينجير_ثريد_سيتينجس_افتراضي_لغة": "fbmessenger.thread_settings.DEFAULT_LOCALE",
    "فبميسينجير_خطأ_ميساجيس_تشاراكتير_LIMIT_ميساج": "fbmessenger.error_messages.CHARACTER_LIMIT_MESSAGE",
    "فبميسينجير_كويك_ريبليس_تشاراكتير_LIMIT_ميساج": "fbmessenger.quick_replies.CHARACTER_LIMIT_MESSAGE",
    "فبميسينجير_يليمينتس_تشاراكتير_LIMIT_ميساج": "fbmessenger.elements.CHARACTER_LIMIT_MESSAGE",
}

IMPORT_MODULES = ['fbmessenger', 'fbmessenger.attachments', 'fbmessenger.elements', 'fbmessenger.error_messages', 'fbmessenger.quick_replies', 'fbmessenger.sender_actions', 'fbmessenger.templates', 'fbmessenger.thread_settings']
IMPORT_CHECK = r"(?<![\w.])(?:fbmessenger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FBMESSENGER_HELP = [
    "# fbmessenger - مكتبة fbmessenger للغة APL",
]

_FBMESSENGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fbmessenger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FBMESSENGER_CONSTS:
        return FBMESSENGER_CONSTS[word]
    if word in FBMESSENGER_FUNCS:
        return FBMESSENGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FBMESSENGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FBMESSENGER_TOKEN.sub(_fbmessenger_replace, text)
