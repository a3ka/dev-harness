// НЕ БАРЬЕР: observation-only adapter for the existing exported library API.
import { pathToFileURL } from 'node:url';
const [source, root, contract] = process.argv.slice(2);
const { loadFrozenSpec } = await import(pathToFileURL(source).href);
process.stdout.write(JSON.stringify(loadFrozenSpec(root, contract)) + '\n');
