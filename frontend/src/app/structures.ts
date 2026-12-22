// Positions are percentages across the map and row numbers down it.
export const structures = {
  set: {
    name: 'Set',
    symbol: 'S',
    x: 50,
    row: 0,
    definition:
      'A collection of distinct objects. Membership tells you whether a given object belongs to the collection.',
    example: 'The set {0, 1, 2} has three elements.',
  },
  group: {
    name: 'Group',
    symbol: '(G, ·)',
    x: 50,
    row: 1,
    definition:
      'A set with an associative binary operation, an identity element and an inverse for every element.',
    example:
      'The integers under addition form a group. The identity is 0 and the inverse of n is −n.',
  },
  abelian: {
    name: 'Abelian group',
    symbol: '(A, +)',
    x: 50,
    row: 2,
    definition: 'A group in which the operation commutes. For any two elements, a + b = b + a.',
    example: 'Adding two translations of the plane gives the same result in either order.',
  },
  ring: {
    name: 'Ring',
    symbol: '(R, +, ·)',
    x: 68,
    row: 3,
    definition:
      'An abelian group under addition with associative multiplication that distributes over addition. Here rings have a multiplicative identity.',
    example:
      'The integers form a ring. You can add, subtract and multiply without leaving the integers.',
  },
  module: {
    name: 'Module',
    symbol: 'R × M → M',
    x: 28,
    row: 4,
    definition:
      'An abelian group with scalar multiplication by a ring. Scaling distributes over both sums, respects multiplication and scaling by 1 changes nothing.',
    example: 'Integer pairs form a module over the integers. Scaling (2, 3) by 4 gives (8, 12).',
  },
  field: {
    name: 'Field',
    symbol: '𝔽',
    x: 72,
    row: 4,
    definition:
      'A commutative ring with 0 ≠ 1 in which every nonzero element has a multiplicative inverse.',
    example: 'The rational numbers form a field. The inverse of 2/3 is 3/2.',
  },
  vector: {
    name: 'Vector space',
    symbol: '𝔽 × V → V',
    x: 50,
    row: 5,
    definition:
      'A module whose scalars form a field. You can add vectors and scale them by any element of the field.',
    example: 'In the real plane ℝ², doubling (1, 2) and adding (3, 0) gives (5, 4).',
  },
  normed: {
    name: 'Normed space',
    symbol: '‖v‖',
    x: 28,
    row: 6,
    definition:
      'A real or complex vector space with a length function that vanishes only at zero, scales by the absolute value of a scalar and satisfies the triangle inequality.',
    example: 'In the plane with the Manhattan norm, the length of (3, 4) is |3| + |4| = 7.',
  },
  inner: {
    name: 'Inner product space',
    symbol: '⟨u, v⟩',
    x: 72,
    row: 6,
    definition:
      'A real or complex vector space with a positive definite, conjugate symmetric product that is linear in one argument. It determines lengths and orthogonality.',
    example:
      'In ℝ² with the dot product, (1, 0) and (0, 1) are perpendicular because their product is zero.',
  },
  banach: {
    name: 'Banach space',
    symbol: '(B, ‖·‖)',
    x: 28,
    row: 7,
    definition:
      'A complete normed space. Every Cauchy sequence converges to a point within the space.',
    example:
      'Continuous real functions on [0, 1] form a Banach space under the maximum absolute value norm.',
  },
  hilbert: {
    name: 'Hilbert space',
    symbol: '(H, ⟨·, ·⟩)',
    x: 72,
    row: 7,
    definition:
      'An inner product space that is complete for the norm induced by its inner product.',
    example:
      'Square-summable real sequences form a Hilbert space with the sum of coordinate products as their inner product.',
  },
};

export type StructureId = keyof typeof structures;
export const ids = Object.keys(structures) as StructureId[];

export const links: { from: StructureId; to: StructureId; idea: string }[] = [
  { from: 'set', to: 'group', idea: 'Equip the set with a group operation.' },
  { from: 'group', to: 'abelian', idea: 'Require the group operation to commute.' },
  { from: 'abelian', to: 'ring', idea: 'Keep addition and introduce multiplication.' },
  { from: 'abelian', to: 'module', idea: 'Module elements add as an abelian group.' },
  { from: 'ring', to: 'module', idea: 'The ring supplies the scalars.' },
  {
    from: 'ring',
    to: 'field',
    idea: 'Require commutative multiplication, 0 ≠ 1 and inverses for nonzero elements.',
  },
  { from: 'module', to: 'vector', idea: 'Keep the rules for addition and scalar multiplication.' },
  { from: 'field', to: 'vector', idea: 'Use a field as the ring of scalars.' },
  { from: 'vector', to: 'normed', idea: 'Assign lengths to vectors using a norm.' },
  { from: 'vector', to: 'inner', idea: 'Introduce a product that measures alignment.' },
  { from: 'normed', to: 'banach', idea: 'Require completeness in the norm.' },
  { from: 'inner', to: 'hilbert', idea: 'Require completeness in the induced norm.' },
  { from: 'banach', to: 'hilbert', idea: 'Require the Banach norm to come from an inner product.' },
];
