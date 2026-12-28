// Asks TensorPass's own question filter about each question of questions.json, in every language, and keeps what it refuses.
//
//     npm install --no-save @tensorpass/aiconnect
//     node 1-research/bugs/filter.mjs
//
// Nothing is sent to an AI: the filter runs here, as it runs on the page. What it refuses goes to the list "To check".
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const here = (name) => new URL(name, import.meta.url);
const from = process.argv[2]; // a local copy of the package, to try a version that is not published yet
const { validateQuestion } = await import(from ? pathToFileURL(`${from}/dist/index.js`) : '@tensorpass/aiconnect');
const manifest = from ? pathToFileURL(`${from}/package.json`) : here('../../node_modules/@tensorpass/aiconnect/package.json');
const { version } = JSON.parse(readFileSync(manifest, 'utf8'));
const questions = JSON.parse(readFileSync(here('questions.json'), 'utf8'));

const refused = {};
for (const { id, text } of questions) {
  const stopped = Object.keys(text).filter((language) => !validateQuestion(text[language]).ok);
  if (stopped.length) {
    refused[id] = stopped;
  }
}
const lines = Object.entries(refused).map(([id, languages]) => `  ${JSON.stringify(id)}: ${JSON.stringify(languages)}`);
writeFileSync(here('filter.json'), `{\n "version": "${version}",\n "refused": {\n${lines.join(',\n')}\n }\n}\n`);
console.log(version, refused);
