const apply = on => document.documentElement?.toggleAttribute("data-slop-sans", on);
browser.storage.local.get({on: true}).then(s => apply(s.on));
browser.storage.onChanged.addListener(c => c.on && apply(c.on.newValue));
