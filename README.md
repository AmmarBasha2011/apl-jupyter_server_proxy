Last updated: 2026-12-04

# مكتبة jupyter_server_proxy للغة APL

مكتبة jupyter_server_proxy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jupyter_server_proxy`.

## التثبيت

```
عمار مكتبة تحميل jupyter_server_proxy
```

أو من داخل مشروعك:

```apl
استورد jupyter_server_proxy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jupyter_server_proxy`، فلازم تكون متسطبة:

```
pip install jupyter_server_proxy
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 100، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جوبيتير_سيرفير_بروكسي_إعداد_جلب_ينتريبوينت_سيرفير_بروسيسيس` | `jupyter_server_proxy.config.get_entrypoint_server_processes` | دالة |
| `جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروسيس` | `jupyter_server_proxy.config.ServerProcess` | دالة |
| `جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروسيس_جلب_بروكسي_أساس_كلاس` | `jupyter_server_proxy.config.ServerProcess.get_proxy_base_class` | دالة |
| `جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروسيس_جلب_بروكسي_اتريبوتيس` | `jupyter_server_proxy.config.ServerProcess.get_proxy_attributes` | دالة |
| `جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروسيس_ماك_بروكسي_هاندلير` | `jupyter_server_proxy.config.ServerProcess.make_proxy_handler` | دالة |
| `جوبيتير_سيرفير_بروكسي_إعداد_سيرفير_بروكسي` | `jupyter_server_proxy.config.ServerProxy` | دالة |
| `جوبيتير_سيرفير_بروكسي_إعداد_لاونتشير_ينتري` | `jupyter_server_proxy.config.LauncherEntry` | دالة |
| `جوبيتير_سيرفير_بروكسي_إعداد_ماك_سيرفير_بروسيس` | `jupyter_server_proxy.config.make_server_process` | دالة |
| `جوبيتير_سيرفير_بروكسي_إعداد_ماك_هاندليرس` | `jupyter_server_proxy.config.make_handlers` | دالة |
| `جوبيتير_سيرفير_بروكسي_ابي_سيرفيرس_معلومات_هاندلير` | `jupyter_server_proxy.api.ServersInfoHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_ابي_سيرفيرس_معلومات_هاندلير_جلب` | `jupyter_server_proxy.api.ServersInfoHandler.get` | دالة |
| `جوبيتير_سيرفير_بروكسي_ابي_سيرفيرس_معلومات_هاندلير_ينيتياليز` | `jupyter_server_proxy.api.ServersInfoHandler.initialize` | دالة |
| `جوبيتير_سيرفير_بروكسي_ابي_يكون_هاندلير` | `jupyter_server_proxy.api.IconHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_ابي_يكون_هاندلير_جلب` | `jupyter_server_proxy.api.IconHandler.get` | دالة |
| `جوبيتير_سيرفير_بروكسي_ابي_يكون_هاندلير_ينيتياليز` | `jupyter_server_proxy.api.IconHandler.initialize` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_بروتوكول` | `jupyter_server_proxy.rawsocket.RawSocketProtocol` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_بروتوكول_بيانات_ريسيفيد` | `jupyter_server_proxy.rawsocket.RawSocketProtocol.data_received` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_بروتوكول_كونيكتيون_لوست` | `jupyter_server_proxy.rawsocket.RawSocketProtocol.connection_lost` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير` | `jupyter_server_proxy.rawsocket.RawSocketHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_بروكسي` | `jupyter_server_proxy.rawsocket.RawSocketHandler.proxy` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_بروكسي_افتح` | `jupyter_server_proxy.rawsocket.RawSocketHandler.proxy_open` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_عند_أغلق` | `jupyter_server_proxy.rawsocket.RawSocketHandler.on_close` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_عند_بينج` | `jupyter_server_proxy.rawsocket.RawSocketHandler.on_ping` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_راو_سوكيت_هاندلير_عند_ميساج` | `jupyter_server_proxy.rawsocket.RawSocketHandler.on_message` | دالة |
| `جوبيتير_سيرفير_بروكسي_راوسوكيت_سوبيرفيس_اند_راو_سوكيت_هاندلير` | `jupyter_server_proxy.rawsocket.SuperviseAndRawSocketHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_أضف_سلاش_هاندلير` | `jupyter_server_proxy.handlers.AddSlashHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_أضف_سلاش_هاندلير_جلب` | `jupyter_server_proxy.handlers.AddSlashHandler.get` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير` | `jupyter_server_proxy.handlers.ProxyHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_احذف` | `jupyter_server_proxy.handlers.ProxyHandler.delete` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_افتح` | `jupyter_server_proxy.handlers.ProxyHandler.open` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_باتش` | `jupyter_server_proxy.handlers.ProxyHandler.patch` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بروكسي` | `jupyter_server_proxy.handlers.ProxyHandler.proxy` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بروكسي_افتح` | `jupyter_server_proxy.handlers.ProxyHandler.proxy_open` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بروكسي_ريكويست_خيارات` | `jupyter_server_proxy.handlers.ProxyHandler.proxy_request_options` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بروكسي_ريكويست_هيديرس` | `jupyter_server_proxy.handlers.ProxyHandler.proxy_request_headers` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بريبار` | `jupyter_server_proxy.handlers.ProxyHandler.prepare` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بوت` | `jupyter_server_proxy.handlers.ProxyHandler.put` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_بوست` | `jupyter_server_proxy.handlers.ProxyHandler.post` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_تشيك_كسرف_كوكي` | `jupyter_server_proxy.handlers.ProxyHandler.check_xsrf_cookie` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_تشيك_وريجين` | `jupyter_server_proxy.handlers.ProxyHandler.check_origin` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_جلب_ريكويست_هيديرس_وفيريد` | `jupyter_server_proxy.handlers.ProxyHandler.get_request_headers_override` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_جلب_كلينت_وري` | `jupyter_server_proxy.handlers.ProxyHandler.get_client_uri` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_خيارات` | `jupyter_server_proxy.handlers.ProxyHandler.options` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_رأس` | `jupyter_server_proxy.handlers.ProxyHandler.head` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_سيليكت_سوبروتوكول` | `jupyter_server_proxy.handlers.ProxyHandler.select_subprotocol` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_عند_أغلق` | `jupyter_server_proxy.handlers.ProxyHandler.on_close` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_عند_بونج` | `jupyter_server_proxy.handlers.ProxyHandler.on_pong` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_عند_بينج` | `jupyter_server_proxy.handlers.ProxyHandler.on_ping` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_عند_ميساج` | `jupyter_server_proxy.handlers.ProxyHandler.on_message` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_بروكسي_هاندلير_هتب_جلب` | `jupyter_server_proxy.handlers.ProxyHandler.http_get` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير` | `jupyter_server_proxy.handlers.RemoteProxyHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_احذف` | `jupyter_server_proxy.handlers.RemoteProxyHandler.delete` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_افتح` | `jupyter_server_proxy.handlers.RemoteProxyHandler.open` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_باتش` | `jupyter_server_proxy.handlers.RemoteProxyHandler.patch` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_بروكسي` | `jupyter_server_proxy.handlers.RemoteProxyHandler.proxy` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_بوت` | `jupyter_server_proxy.handlers.RemoteProxyHandler.put` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_بوست` | `jupyter_server_proxy.handlers.RemoteProxyHandler.post` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_خيارات` | `jupyter_server_proxy.handlers.RemoteProxyHandler.options` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_رأس` | `jupyter_server_proxy.handlers.RemoteProxyHandler.head` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريموت_بروكسي_هاندلير_هتب_جلب` | `jupyter_server_proxy.handlers.RemoteProxyHandler.http_get` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ريوريتابل_ريسبونس` | `jupyter_server_proxy.handlers.RewritableResponse` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_افتح` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler.open` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_بروكسي` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler.proxy` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_جلب_كمد` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler.get_cmd` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_جلب_كود` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler.get_cwd` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_جلب_مهلة` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler.get_timeout` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_جلب_ينف` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler.get_env` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_ينسور_بروسيس` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler.ensure_process` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سوبيرفيس_اند_بروكسي_هاندلير_ينيتياليز` | `jupyter_server_proxy.handlers.SuperviseAndProxyHandler.initialize` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_سيتوب_هاندليرس` | `jupyter_server_proxy.handlers.setup_handlers` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير` | `jupyter_server_proxy.handlers.LocalProxyHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_احذف` | `jupyter_server_proxy.handlers.LocalProxyHandler.delete` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_افتح` | `jupyter_server_proxy.handlers.LocalProxyHandler.open` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_باتش` | `jupyter_server_proxy.handlers.LocalProxyHandler.patch` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_بروكسي` | `jupyter_server_proxy.handlers.LocalProxyHandler.proxy` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_بوت` | `jupyter_server_proxy.handlers.LocalProxyHandler.put` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_بوست` | `jupyter_server_proxy.handlers.LocalProxyHandler.post` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_خيارات` | `jupyter_server_proxy.handlers.LocalProxyHandler.options` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_رأس` | `jupyter_server_proxy.handlers.LocalProxyHandler.head` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_لوكال_بروكسي_هاندلير_هتب_جلب` | `jupyter_server_proxy.handlers.LocalProxyHandler.http_get` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_احذف` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.delete` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_افتح` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.open` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_باتش` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.patch` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_بروكسي` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.proxy` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_بوت` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.put` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_بوست` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.post` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_خيارات` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.options` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_رأس` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.head` | دالة |
| `جوبيتير_سيرفير_بروكسي_هاندليرس_ناميد_لوكال_بروكسي_هاندلير_هتب_جلب` | `jupyter_server_proxy.handlers.NamedLocalProxyHandler.http_get` | دالة |
| `جوبيتير_سيرفير_بروكسي_وتيلس_استدعاء_ويث_اسكيد_ارجس` | `jupyter_server_proxy.utils.call_with_asked_args` | دالة |
| `جوبيتير_سيرفير_بروكسي_ونيكسوك_ونيكس_ريسولفير` | `jupyter_server_proxy.unixsock.UnixResolver` | دالة |
| `جوبيتير_سيرفير_بروكسي_ونيكسوك_ونيكس_ريسولفير_ريسولف` | `jupyter_server_proxy.unixsock.UnixResolver.resolve` | دالة |
| `جوبيتير_سيرفير_بروكسي_ونيكسوك_ونيكس_ريسولفير_ينيتياليز` | `jupyter_server_proxy.unixsock.UnixResolver.initialize` | دالة |
| `جوبيتير_سيرفير_بروكسي_ويبسوكيت_بينجابل_WS_كلينت_كونيكتيون` | `jupyter_server_proxy.websocket.PingableWSClientConnection` | دالة |
| `جوبيتير_سيرفير_بروكسي_ويبسوكيت_بينجابل_WS_كلينت_كونيكتيون_عند_بينج` | `jupyter_server_proxy.websocket.PingableWSClientConnection.on_ping` | دالة |
| `جوبيتير_سيرفير_بروكسي_ويبسوكيت_بينجابل_وس_كونيكت` | `jupyter_server_proxy.websocket.pingable_ws_connect` | دالة |
| `جوبيتير_سيرفير_بروكسي_ويبسوكيت_ويب_سوكيت_هاندلير_ميكسين` | `jupyter_server_proxy.websocket.WebSocketHandlerMixin` | دالة |
| `جوبيتير_سيرفير_بروكسي_ويبسوكيت_ويب_سوكيت_هاندلير_ميكسين_جلب` | `jupyter_server_proxy.websocket.WebSocketHandlerMixin.get` | دالة |
