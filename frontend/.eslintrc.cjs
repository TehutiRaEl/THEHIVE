module.exports = {
  root: true,
  env: { browser: true, es2020: true, node: true },
  extends: [
    'eslint:recommended',
    'plugin:@typescript-eslint/recommended',
    'plugin:react-hooks/recommended',
    'plugin:jsx-a11y/recommended',
  ],
  // Lint what ships. These folders are PARKED (FE-006/FE-014) and excluded from tsconfig.build.json
  // too. The three orphan components are mounted by BATCH-FE WP-6: delete their lines from here in
  // the same pull request that mounts them, so they are linted from the day they ship.
  ignorePatterns: [
    'dist', '.eslintrc.cjs', 'vite.config.ts',
    'src/worlds', 'src/voxel', 'src/xp', 'src/avatars', 'src/conversation', 'src/parked',
    'src/components/MemoryGraphEnhanced.tsx', 'src/components/ConstitutionVisualizer.tsx', 'src/components/MissionTimeline.tsx',
  ],
  parser: '@typescript-eslint/parser',
  plugins: ['react-refresh'],
  rules: {
    'react-refresh/only-export-components': [
      'warn',
      { allowConstantExport: true },
    ],
    '@typescript-eslint/no-unused-vars': ['warn', { argsIgnorePattern: '^_' }],
    '@typescript-eslint/explicit-function-return-type': 'off',
    '@typescript-eslint/explicit-module-boundary-types': 'off',
    'jsx-a11y/anchor-is-valid': 'off',
  },
  settings: {
    react: {
      version: '18.2.0',
    },
  },
}
