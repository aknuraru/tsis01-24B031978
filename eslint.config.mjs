// ESLint flat config for the browser scripts in src/ (no plugins needed).
export default [
  {
    files: ["src/assets/js/**/*.js"],
    languageOptions: {
      ecmaVersion: 2018,
      sourceType: "script",
      globals: { window: "readonly", document: "readonly", navigator: "readonly", URL: "readonly",
                 URLSearchParams: "readonly", CustomEvent: "readonly", IntersectionObserver: "readonly" }
    },
    rules: {
      "no-unused-vars": ["error", { "caughtErrors": "none" }], "no-undef": "error", "eqeqeq": "error",
      "no-implied-eval": "error", "no-eval": "error", "no-redeclare": "error"
    }
  }
];
