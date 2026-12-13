/**
 * Etapp 6 (1.9): old module IDs that went into another module when the Grundkurs was cut into ten-word
 * modules (data/moduleAliases.json). Stored user data is not rewritten: an old ID in a link, a bookmark or
 * the learner's queue ("Min kö") is resolved when it is read. Progress kept under an old ID stays as it is
 * (the words already have their review cards).
 */
import aliasFile from './data/moduleAliases.json';

const aliases: Readonly<Record<string, string>> = aliasFile.aliases;

/** The module an old ID now points to, or the ID itself. Follows chains (an alias of an alias). */
export function resolveModuleAlias(id: string): string {
  let cur = id;
  for (let i = 0; i < 10 && aliases[cur]; i++) cur = aliases[cur]!;
  return cur;
}

export function isModuleAlias(id: string): boolean {
  return id in aliases;
}

export const MODULE_ALIASES = aliases;
