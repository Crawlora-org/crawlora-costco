import { CostcoClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CostcoClient({ apiKey });

  const search = await client.search({ query: "olive oil" });
  console.log("search", search);
  const product = await client.product({ id: "100368230" });
  console.log("product", product);
