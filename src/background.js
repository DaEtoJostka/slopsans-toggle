const isOn = async () => (await browser.storage.local.get({on: true})).on;
function draw(on) {
  browser.browserAction.setIcon({path: on ? "on.svg" : "off.svg"});
  browser.browserAction.setTitle({title: browser.i18n.getMessage(on ? "on" : "off")});
}
const toggle = async () => browser.storage.local.set({on: !(await isOn())});
browser.browserAction.onClicked.addListener(toggle);
browser.commands.onCommand.addListener(toggle);
browser.storage.onChanged.addListener(c => c.on && draw(c.on.newValue));
isOn().then(draw);
