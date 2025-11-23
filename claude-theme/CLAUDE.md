# Claude One Theme

A VS Code color theme based on the One Dark and One Light color schemes, meticulously configured for accurate syntax highlighting across multiple programming languages.

## Overview

This theme was converted from the Zed editor's One theme and extensively customized to provide consistent, precise syntax highlighting for Python, Rust, C, C++, TypeScript, JavaScript, and Cython.

## Installation

The theme is installed at: `~/.vscode/extensions/claude.claude-one-theme-1.0.0/`

After making changes to the source files in `/Users/wea/src/one-zed/claude-theme/`, copy them to the extension directory:

```bash
cp -r /Users/wea/src/one-zed/claude-theme/themes ~/.vscode/extensions/claude.claude-one-theme-1.0.0/
```

Then reload VS Code to see the changes.

## Color Scheme

### Dark Theme Colors
- **Purple** (#b477cfff) - Keywords (not italicized)
- **Cyan** (#6eb4bfff) - Types, operators, type-related elements
- **Blue** (#73ade9ff) - Function/method calls
- **Red** (#d07277ff) - Properties, enum members (in TypeScript)
- **Orange** (#bf956aff) - `self` parameter, constants, module names
- **Light Yellow** (#dfc184ff) - CAPS constants, macros, static declarations
- **Green** (#a1c181ff) - Strings (including quotation marks)
- **Gray** (#acb2beff) - Default text, operators (language-specific), brackets

### Light Theme Colors
- **Purple** (#a449abff) - Keywords (not italicized)
- **Cyan** (#3882b7ff) - Types, operators, type-related elements
- **Blue** (#5b79e3ff) - Function/method calls
- **Red** (#d3604fff) - Properties, enum members (in TypeScript)
- **Orange** (#ad6e25ff) - `self` parameter, constants, module names
- **Yellow** (#b5870eff) - CAPS constants, macros, static declarations
- **Green** (#649f57ff) - Strings (including quotation marks)
- **Dark Gray** (#242529ff) - Default text, operators (language-specific)

## Language Support

### Python
- **Keywords**: Purple, not italicized
  - `def`, `class`, `if`, `for`, `while`, `return`, `import`, `from`, `global`, `nonlocal`, `lambda`, etc.
- **Types**: Cyan
  - `str`, `int`, `bool`, `float`, `List`, `Dict`, `Optional`, etc.
- **Properties**: Red
  - `self.name`, `obj.property`, etc.
- **Function/method calls**: Blue
  - `print()`, `len()`, `append()`, etc.
- **`self` parameter**: Orange (semantic token: `selfParameter`)
- **CAPS constants**: Light yellow
- **String quotation marks**: Green (same as strings)
- **Kwargs in function calls**: Blue
- **Brackets/parentheses**: Uniform gray (not rainbow)

### Rust
- **Keywords**: Purple, not italicized
  - `fn`, `let`, `mut`, `if`, `match`, `impl`, `trait`, `struct`, `enum`, etc.
- **Types**: Cyan
  - `u8`, `i32`, `String`, `Vec`, `Option`, etc.
- **CAPS constants**: Light yellow (e.g., `MAX_SIZE`)
- **Module/crate names**: Orange (e.g., `std`, `collections`)
- **Properties**: Red
- **Function/method calls**: Blue
- **Macros**: Yellow (e.g., `println!`, `vec!`)
- **`self` keyword**: Orange
- **`super` keyword**: Purple, not italicized
- **`::` separator**: Gray
- **`&` borrow operator**: Cyan (semantic token: `punctuation:rust`)
- **Operators**: Cyan

### C/C++
- **Keywords**: Purple, not italicized
  - `const`, `extern`, `class`, `public`, `protected`, `private`, `static`, `struct`, `enum`, `template`, `namespace`, etc.
- **Built-in types**: Cyan
  - `int`, `char`, `bool`, `unsigned int`, `unsigned char`, etc.
- **Function calls**: Blue
- **Preprocessor macros**: Yellow
- **Arithmetic operators and pointer modifiers** (`*`, `&`): Cyan
- **Preprocessor directives**: Purple
- **Reference modifier**: Cyan
- **Scope resolution** (`::`): Orange
- **Function definitions**: Blue

### TypeScript/JavaScript
- **Keywords**: Purple, not italicized
  - `class`, `constructor`, `public`, `private`, `protected`, `readonly`, `async`, `await`, `const`, `let`, `var`, `function`, `return`, `if`, `for`, `while`, `import`, `export`, `type`, `interface`, `enum`, etc.
- **Types**: Cyan
  - `string`, `number`, `boolean`, `any`, `unknown`, `void`, `Promise`, `Array`, etc.
- **Properties**: Red
- **Function/method calls**: Blue
- **Enum members** (with declaration/readonly modifiers): Red
- **Import aliases**: Gray
- **All operators**: Cyan

### Cython
- **Keywords**: Purple, not italicized
  - `cimport`, `cdef`, `cpdef`, etc.
- **CAPS constants**: Yellow
- **Function call arguments**: Cyan
- **Properties** (indexed names): Red
- **`self` parameter**: Orange

## Key Design Decisions

### Semantic Tokens vs Textmate Scopes
VS Code uses two systems for syntax highlighting:
1. **Textmate scopes**: Traditional grammar-based highlighting (e.g., `variable.parameter.function-call.python`)
2. **Semantic tokens**: Language server-provided highlighting (e.g., `parameter:python`)

**Important**: Semantic tokens always take precedence over textmate scopes. This theme configures both to ensure consistent highlighting.

### Language-Specific Rules
Due to differences in how language servers (Pylance, rust-analyzer, TypeScript Server, clangd) provide semantic tokens, each language requires specific rules:

- Python: `selfParameter` semantic token for `self`
- Rust: `punctuation:rust` for borrow operators, `const:rust` for CAPS constants
- C/C++: Extensive textmate scope rules due to limited semantic token support
- TypeScript: `enumMember.declaration.readonly` for enum values

### No Italics Policy
All keywords, modifiers, and type annotations are explicitly set to not be italicized (`fontStyle: ""`). This overrides VS Code's default italic styling for keywords.

### Uniform Bracket Colors
The theme disables VS Code's rainbow bracket colorization by setting all `editorBracketHighlight.foreground1-6` to the same gray color.

## File Structure

```
claude-theme/
├── package.json                          # Extension manifest
├── themes/
│   ├── one-dark-color-theme.json        # Dark theme
│   └── one-light-color-theme.json       # Light theme
└── CLAUDE.md                             # This file
```

## Theme Configuration Sections

Each theme file contains three main sections:

1. **`colors`**: UI colors (editor background, sidebar, status bar, etc.)
2. **`semanticTokenColors`**: Language server-provided semantic highlighting
3. **`tokenColors`**: Grammar-based textmate scope highlighting

## Common Patterns

### Adding Support for a New Language

1. **Identify the scopes**: Use VS Code's "Developer: Inspect Editor Tokens and Scopes" to find textmate scopes and semantic token types
2. **Add textmate scope rules**: Add scopes to existing color groups or create new rules
3. **Add semantic token rules**: Use format `tokenType.modifier:language` (e.g., `parameter.declaration:python`)
4. **Test thoroughly**: Semantic tokens load asynchronously, so reload VS Code and check that colors persist

### Debugging Color Issues

If a color appears briefly then changes:
- The textmate scope is correct, but a semantic token is overriding it
- Check the semantic token type/modifiers in the inspector
- Add a semantic token rule with the exact type and modifiers

## Limitations

- **Rust type names vs module names**: Both use the `namespace` semantic token from rust-analyzer, so type names like `usize` appear orange instead of cyan
- **Language-specific rules required**: No universal way to configure all languages at once; each requires specific rules
- **Semantic token precedence**: Cannot use textmate scopes to override semantic tokens

## Development History

This theme was developed through iterative refinement:
1. Initial conversion from Zed's One theme
2. Python syntax highlighting fixes (properties, kwargs, keywords, string quotes, brackets)
3. Rust support with rust-analyzer semantic tokens
4. C/C++ comprehensive syntax rules
5. TypeScript/JavaScript/JSX support
6. Cython support

Each language required inspecting specific tokens and adding both textmate scope and semantic token rules to achieve accurate highlighting.
