import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CostcoClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-costco-js/0.1.0" });
    this["categories"] = (...args) => this.request("costco-categories", ...args);
    this["product"] = (...args) => this.request("costco-product", ...args);
    this["productAvailability"] = (...args) => this.request("costco-product-availability", ...args);
    this["productReviews"] = (...args) => this.request("costco-product-reviews", ...args);
    this["search"] = (...args) => this.request("costco-search", ...args);
    this["warehouses"] = (...args) => this.request("costco-warehouses", ...args);
  }
}

export { CostcoClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CostcoClient;
