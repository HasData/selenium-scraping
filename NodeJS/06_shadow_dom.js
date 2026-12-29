import { Builder, By } from "selenium-webdriver";
import chrome from "selenium-webdriver/chrome.js";

async function main() {
  const driver = await new Builder().forBrowser("chrome").setChromeOptions(new chrome.Options().addArguments("--headless")).build();

  try {
    await driver.get("https://the-internet.herokuapp.com/shadowdom");

    // Example of accessing shadow DOM element
    const host = await driver.findElement(By.css("my-paragraph"));
    const shadowRoot = await host.getShadowRoot();
    const child = await shadowRoot.findElement(By.css("slot"));

    console.log("Found element inside shadow DOM:", !!child);
  } finally {
    await driver.quit();
  }
}

main();
