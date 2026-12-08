import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {TextDecoder} from 'node:util';

const sdk = process.argv[2];
if (!sdk) throw new Error('Supply the verified TypeScript SDK entry point.');
const {Document} = await import(pathToFileURL(resolve(sdk)).href);
const text = new TextDecoder('utf-8', {fatal: true}).decode(readFileSync(0));
process.stdout.write(`${JSON.stringify(new Document(text).value)}\n`);
