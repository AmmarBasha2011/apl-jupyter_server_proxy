"""مولّد تلقائياً — مكتبة jupyter_server_proxy لـ APL.

مكتبة jupyter_server_proxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_server_proxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_SERVER_PROXY_FUNCS = {
    "جوبيتير_سيرفير_بروكسي_إعداد_جلب_ينتريبوينت_سيرفير_بروسيسيس": "jupyter_server_proxy.config.get_entrypoint_server_processes",
    "جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروسيس": "jupyter_server_proxy.config.ServerProcess",
    "جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروسيس_جلب_بروكسي_أساس_كلاس": "jupyter_server_proxy.config.ServerProcess.get_proxy_base_class",
    "جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروسيس_جلب_بروكسي_اتريبوتيس": "jupyter_server_proxy.config.ServerProcess.get_proxy_attributes",
    "جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروسيس_ماك_بروكسي_هاندلير": "jupyter_server_proxy.config.ServerProcess.make_proxy_handler",
    "جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروكسي": "jupyter_server_proxy.config.ServerProxy",
    "جوبيتير_سيرفير_بروكسي_إعداد_لاونتشير_ينتري": "jupyter_server_proxy.config.LauncherEntry",
    "جوبيتير_سيرفير_بروكسي_إعداد_ماك_سيرفير_بروسيس": "jupyter_server_proxy.config.make_server_process",
    "جوبيتير_سيرفير_بروكسي_إعداد_ماك_هاندليرس": "jupyter_server_proxy.config.make_handlers",
    "جوبيتير_سيرفير_بروكسي_ابي_سيرفيرس_معلومات_هاندلير": "jupyter_server_proxy.api.ServersInfoHandler",
    "جوبيتير_سيرفير_بروكسي_ابي_سيرفيرس_معلومات_هاندلير_جلب": "jupyter_server_proxy.api.ServersInfoHandler.get",
    "جوبيتير_سيرفير_بروكسي_ابي_سيرفيرس_معلومات_هاندلير_ينيتياليز": "jupyter_server_proxy.api.ServersInfoHandler.initialize",
    "جوبيتير_سيرفير_بروكسي_ابي_يكون_هاندلير": "jupyter_server_proxy.api.IconHandler",
    "جوبيتير_سيرفير_بروكسي_ابي_يكون_هاندلير_جلب": "jupyter_server_proxy.api.IconHandler.get",
    "جوبيتير_سيرفير_بروكسي_ابي_يكون_هاندلير_ينيتياليز": "jupyter_server_proxy.api.IconHandler.initialize",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_بروتوكول": "jupyter_server_proxy.rawsocket.RawSocketProtocol",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_بروتوكول_بيانات_ريسيفيد": "jupyter_server_proxy.rawsocket.RawSocketProtocol.data_received",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_بروتوكول_كونيكتيون_لوست": "jupyter_server_proxy.rawsocket.RawSocketProtocol.connection_lost",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير": "jupyter_server_proxy.rawsocket.RawSocketHandler",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_بروكسي": "jupyter_server_proxy.rawsocket.RawSocketHandler.proxy",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_بروكسي_افتح": "jupyter_server_proxy.rawsocket.RawSocketHandler.proxy_open",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_عند_أغلق": "jupyter_server_proxy.rawsocket.RawSocketHandler.on_close",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_عند_بينج": "jupyter_server_proxy.rawsocket.RawSocketHandler.on_ping",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_عند_ميساج": "jupyter_server_proxy.rawsocket.RawSocketHandler.on_message",
    "جوبيتير_سيرفير_بروكسي_راوسوكيت_سوبيرفيس_اند_راو_سوكيت_هاندلير": "jupyter_server_proxy.rawsocket.SuperviseAndRawSocketHandler",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_أضف_سلاش_هاندلير": "jupyter_server_proxy.handlers.AddSlashHandler",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_أضف_سلاش_هاندلير_جلب": "jupyter_server_proxy.handlers.AddSlashHandler.get",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير": "jupyter_server_proxy.handlers.ProxyHandler",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_احذف": "jupyter_server_proxy.handlers.ProxyHandler.delete",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_افتح": "jupyter_server_proxy.handlers.ProxyHandler.open",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_باتش": "jupyter_server_proxy.handlers.ProxyHandler.patch",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بروكسي": "jupyter_server_proxy.handlers.ProxyHandler.proxy",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بروكسي_افتح": "jupyter_server_proxy.handlers.ProxyHandler.proxy_open",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بروكسي_ريكويست_خيارات": "jupyter_server_proxy.handlers.ProxyHandler.proxy_request_options",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بروكسي_ريكويست_هيديرس": "jupyter_server_proxy.handlers.ProxyHandler.proxy_request_headers",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بريبار": "jupyter_server_proxy.handlers.ProxyHandler.prepare",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بوت": "jupyter_server_proxy.handlers.ProxyHandler.put",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بوست": "jupyter_server_proxy.handlers.ProxyHandler.post",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_تشيك_كسرف_كوكي": "jupyter_server_proxy.handlers.ProxyHandler.check_xsrf_cookie",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_تشيك_وريجين": "jupyter_server_proxy.handlers.ProxyHandler.check_origin",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_جلب_ريكويست_هيديرس_وفيريد": "jupyter_server_proxy.handlers.ProxyHandler.get_request_headers_override",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_جلب_كلينت_وري": "jupyter_server_proxy.handlers.ProxyHandler.get_client_uri",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_خيارات": "jupyter_server_proxy.handlers.ProxyHandler.options",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_رأس": "jupyter_server_proxy.handlers.ProxyHandler.head",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_سيليكت_سوبروتوكول": "jupyter_server_proxy.handlers.ProxyHandler.select_subprotocol",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_عند_أغلق": "jupyter_server_proxy.handlers.ProxyHandler.on_close",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_عند_بونج": "jupyter_server_proxy.handlers.ProxyHandler.on_pong",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_عند_بينج": "jupyter_server_proxy.handlers.ProxyHandler.on_ping",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_عند_ميساج": "jupyter_server_proxy.handlers.ProxyHandler.on_message",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_هتب_جلب": "jupyter_server_proxy.handlers.ProxyHandler.http_get",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير": "jupyter_server_proxy.handlers.RemoteProxyHandler",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_احذف": "jupyter_server_proxy.handlers.RemoteProxyHandler.delete",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_افتح": "jupyter_server_proxy.handlers.RemoteProxyHandler.open",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_باتش": "jupyter_server_proxy.handlers.RemoteProxyHandler.patch",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_بروكسي": "jupyter_server_proxy.handlers.RemoteProxyHandler.proxy",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_بوت": "jupyter_server_proxy.handlers.RemoteProxyHandler.put",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_بوست": "jupyter_server_proxy.handlers.RemoteProxyHandler.post",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_خيارات": "jupyter_server_proxy.handlers.RemoteProxyHandler.options",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_رأس": "jupyter_server_proxy.handlers.RemoteProxyHandler.head",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_هتب_جلب": "jupyter_server_proxy.handlers.RemoteProxyHandler.http_get",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ريوريتابل_ريسبونس": "jupyter_server_proxy.handlers.RewritableResponse",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_افتح": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler.open",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_بروكسي": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler.proxy",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_جلب_كمد": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler.get_cmd",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_جلب_كود": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler.get_cwd",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_جلب_مهلة": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler.get_timeout",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_جلب_ينف": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler.get_env",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_ينسور_بروسيس": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler.ensure_process",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_ينيتياليز": "jupyter_server_proxy.handlers.SuperviseAndProxyHandler.initialize",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_سيتوب_هاندليرس": "jupyter_server_proxy.handlers.setup_handlers",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير": "jupyter_server_proxy.handlers.LocalProxyHandler",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_احذف": "jupyter_server_proxy.handlers.LocalProxyHandler.delete",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_افتح": "jupyter_server_proxy.handlers.LocalProxyHandler.open",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_باتش": "jupyter_server_proxy.handlers.LocalProxyHandler.patch",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_بروكسي": "jupyter_server_proxy.handlers.LocalProxyHandler.proxy",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_بوت": "jupyter_server_proxy.handlers.LocalProxyHandler.put",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_بوست": "jupyter_server_proxy.handlers.LocalProxyHandler.post",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_خيارات": "jupyter_server_proxy.handlers.LocalProxyHandler.options",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_رأس": "jupyter_server_proxy.handlers.LocalProxyHandler.head",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_هتب_جلب": "jupyter_server_proxy.handlers.LocalProxyHandler.http_get",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير": "jupyter_server_proxy.handlers.NamedLocalProxyHandler",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_احذف": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.delete",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_افتح": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.open",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_باتش": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.patch",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_بروكسي": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.proxy",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_بوت": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.put",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_بوست": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.post",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_خيارات": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.options",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_رأس": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.head",
    "جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_هتب_جلب": "jupyter_server_proxy.handlers.NamedLocalProxyHandler.http_get",
    "جوبيتير_سيرفير_بروكسي_وتيلس_استدعاء_ويث_اسكيد_ارجس": "jupyter_server_proxy.utils.call_with_asked_args",
    "جوبيتير_سيرفير_بروكسي_ونيكسوك_ونيكس_ريسولفير": "jupyter_server_proxy.unixsock.UnixResolver",
    "جوبيتير_سيرفير_بروكسي_ونيكسوك_ونيكس_ريسولفير_ريسولف": "jupyter_server_proxy.unixsock.UnixResolver.resolve",
    "جوبيتير_سيرفير_بروكسي_ونيكسوك_ونيكس_ريسولفير_ينيتياليز": "jupyter_server_proxy.unixsock.UnixResolver.initialize",
    "جوبيتير_سيرفير_بروكسي_ويبسوكيت_بينجابل_WS_كلينت_كونيكتيون": "jupyter_server_proxy.websocket.PingableWSClientConnection",
    "جوبيتير_سيرفير_بروكسي_ويبسوكيت_بينجابل_WS_كلينت_كونيكتيون_عند_بينج": "jupyter_server_proxy.websocket.PingableWSClientConnection.on_ping",
    "جوبيتير_سيرفير_بروكسي_ويبسوكيت_بينجابل_وس_كونيكت": "jupyter_server_proxy.websocket.pingable_ws_connect",
    "جوبيتير_سيرفير_بروكسي_ويبسوكيت_ويب_سوكيت_هاندلير_ميكسين": "jupyter_server_proxy.websocket.WebSocketHandlerMixin",
    "جوبيتير_سيرفير_بروكسي_ويبسوكيت_ويب_سوكيت_هاندلير_ميكسين_جلب": "jupyter_server_proxy.websocket.WebSocketHandlerMixin.get",
}

JUPYTER_SERVER_PROXY_CONSTS = {
}

IMPORT_MODULES = ['jupyter_server_proxy', 'jupyter_server_proxy.api', 'jupyter_server_proxy.config', 'jupyter_server_proxy.handlers', 'jupyter_server_proxy.rawsocket', 'jupyter_server_proxy.unixsock', 'jupyter_server_proxy.utils', 'jupyter_server_proxy.websocket']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_server_proxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_SERVER_PROXY_HELP = [
    "# jupyter_server_proxy - مكتبة jupyter_server_proxy للغة APL",
]

_JUPYTER_SERVER_PROXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_server_proxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_SERVER_PROXY_CONSTS:
        return JUPYTER_SERVER_PROXY_CONSTS[word]
    if word in JUPYTER_SERVER_PROXY_FUNCS:
        return JUPYTER_SERVER_PROXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_SERVER_PROXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_SERVER_PROXY_TOKEN.sub(_jupyter_server_proxy_replace, text)
