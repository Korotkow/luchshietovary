#!/usr/bin/env python3
"""Insert the Yandex.Metrika counter (115136230) into every HTML page that lacks it.

Idempotent: any page already containing mc.yandex.ru/watch/ is left untouched.
Run before the Pages artifact upload: python3 scripts/insert_metrics.py
"""
import glob
import os
import sys

COUNTER_ID = "115136230"

SNIPPET = """
<!-- Yandex.Metrika counter -->
<script type="text/javascript" >
   (function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
   m[i].l=1*new Date();
   for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) {return;}}
   k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
   })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=115136230', 'ym');

   ym(115136230, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/115136230" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
"""


def main(root="."):
    changed = 0
    total = 0
    for path in sorted(glob.glob(os.path.join(root, "**", "*.html"), recursive=True)):
        total += 1
        try:
            with open(path, encoding="utf-8") as f:
                data = f.read()
        except Exception:
            continue
        if "mc.yandex.ru/watch/" in data:
            continue
        i = data.lower().find("</head>")
        if i < 0:
            continue
        actual = data[i:i + 7]
        data = data[:i] + SNIPPET + actual + data[i + 7:]
        with open(path, "w", encoding="utf-8") as f:
            f.write(data)
        changed += 1
        print("METRIKA INSERTED:", os.path.relpath(path, root).replace(os.sep, "/"))
    print("[insert_metrics] html files: %d, changed: %d" % (total, changed))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
