// mix.js — installs an action group onto a rig class (people: runtime/person/*.js, pets: runtime/pet/*.js).
//
//   export default (RigSVG) => mix(RigSVG, class { serveBowl(pet) { … } }, {
//     lists: { EXCHANGE: ['serveBowl'] },        // which action list(s) of the rig each new action joins
//     keep: ['bowl50c', 'bowlFill50c'],          // state keys `_khep` (back to rest) must leave as they are
//     labels: { lieOnSide: 'Nằm nghiêng' },      // pets: display names (RigThu.TEN_DONG_TAC)
//   });
//
// A group says here what it adds, next to its code, instead of the rig file keeping hand-written lists. Groups are
// installed in a fixed order (the install loop at the end of rig-svg.js / rig-thu.js), so the lists keep a stable order.

/**
 * Copy the methods (and static members) of an action-group class onto the rig class, then register what the group
 * declares in `reg`. A name that already exists is an error: two groups defining the same action would otherwise
 * silently depend on the install order. So is a list or a kept key the rig does not have.
 */
export function mix(Target, Source, reg = {}) {
  for (const [to, from, skip] of [[Target.prototype, Source.prototype, ['constructor']], [Target, Source, ['length', 'name', 'prototype']]])
    for (const key of Object.getOwnPropertyNames(from)) {
      if (skip.includes(key)) continue;
      if (Object.prototype.hasOwnProperty.call(to, key)) throw new Error(`[character] ${Target.name}: "${key}" is defined twice (action groups)`);
      Object.defineProperty(to, key, Object.getOwnPropertyDescriptor(from, key));
    }
  for (const key of Object.keys(reg)) if (!['lists', 'keep', 'labels'].includes(key)) throw new Error(`[character] ${Target.name}: unknown group registration key "${key}"`);
  for (const [list, names] of Object.entries(reg.lists || {})) {
    if (!Array.isArray(Target[list])) throw new Error(`[character] ${Target.name}: no action list "${list}"`);
    for (const name of names) {
      if (typeof Target.prototype[name] !== 'function') throw new Error(`[character] ${Target.name}: "${name}" is listed in ${list} but has no method`);
      Target[list].push(name);
    }
  }
  if (reg.keep) {
    if (!Array.isArray(Target.KEEP)) throw new Error(`[character] ${Target.name}: has no KEEP list`);
    for (const key of reg.keep) if (!Target.KEEP.includes(key)) Target.KEEP.push(key);
  }
  if (reg.labels) Object.assign(Target.TEN_DONG_TAC, reg.labels);
}
