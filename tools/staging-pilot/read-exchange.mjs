import { readFileSync } from "node:fs";
import { validateExchange } from "./staging-consumer.mjs";

const [input] = process.argv.slice(2);
const result = validateExchange(readFileSync(input, "utf8"));
if (result.errors.length) {
  process.stderr.write(JSON.stringify(result.errors) + "\n");
  process.exitCode = 1;
} else {
  process.stdout.write(JSON.stringify(result.view));
}
