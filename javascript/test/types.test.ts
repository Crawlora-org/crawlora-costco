import { CostcoClient } from "../src/index.js";

const client = new CostcoClient({ apiKey: "test-key" });
void client.product({"id": "sample"});
void client.request("costco-product", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("costco-product", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("costco-product", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.product({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("costco-product", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("costco-product", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("costco-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.product();
