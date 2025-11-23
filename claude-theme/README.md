# Claude One Theme for VS Code

A carefully crafted dark and light theme for Visual Studio Code, based on the popular One Dark and One Light color schemes. Designed for precision syntax highlighting across multiple programming languages.

![Theme Preview](https://via.placeholder.com/800x400?text=Claude+One+Dark+Theme)

## Features

- 🎨 **Two Variants**: Dark and Light themes with carefully chosen colors
- 🔍 **Precise Syntax Highlighting**: Meticulously configured for Python, Rust, C/C++, TypeScript, JavaScript, and Cython
- 📝 **Semantic Token Support**: Works seamlessly with language servers (Pylance, rust-analyzer, TypeScript Server, clangd)
- 🚫 **No Italics**: Clean, non-italicized keywords and modifiers throughout
- 🌈 **Consistent Colors**: Uniform bracket colors (no rainbow brackets)
- ✨ **Thoughtful Design**: Every color choice serves a purpose for readability and code comprehension

## Installation

### From Source

1. Copy the theme directory to your VS Code extensions folder:
   ```bash
   cp -r claude-theme ~/.vscode/extensions/claude.claude-one-theme-1.0.0/
   ```

2. Reload VS Code

3. Select the theme:
   - Press `Cmd+K Cmd+T` (Mac) or `Ctrl+K Ctrl+T` (Windows/Linux)
   - Choose "Claude One Dark" or "Claude One Light"

## Color Palette

### Syntax Colors (Dark Theme)

| Element | Color | Example |
|---------|-------|---------|
| Keywords | Purple | `def`, `class`, `if`, `for`, `async` |
| Types | Cyan | `int`, `string`, `Vec<T>`, `Promise` |
| Functions/Methods | Blue | `print()`, `map()`, `fetch()` |
| Properties | Red | `obj.name`, `self.value` |
| Constants (CAPS) | Light Yellow | `MAX_SIZE`, `API_VERSION` |
| Self/This | Orange | `self`, `this` |
| Strings | Green | `"hello"`, `'world'`, `` `template` `` |
| Operators | Cyan | `+`, `-`, `*`, `/`, `&&`, `\|\|` |
| Comments | Gray | `// comment`, `# comment` |

### Syntax Colors (Light Theme)

Same semantic colors with adjusted brightness for light backgrounds.

## Language Support

### ✅ Fully Supported Languages

- **Python**: Complete support including type hints, decorators, f-strings
- **Rust**: Full coverage including macros, traits, lifetimes, and semantic tokens
- **C/C++**: Comprehensive highlighting for templates, namespaces, and modern C++ features
- **TypeScript**: Full support for types, interfaces, enums, decorators
- **JavaScript**: ES6+, JSX, modern JavaScript features
- **Cython**: Python extensions with C-level declarations

### 🎯 Language-Specific Highlights

#### Python
- Proper `self` parameter coloring (orange)
- Kwargs highlighted in function calls (blue)
- CAPS constants in light yellow
- Properties in red
- No italicized keywords

#### Rust
- CAPS constants properly colored (light yellow)
- Module names in orange, type names in cyan
- Macros in yellow (`println!`, `vec!`)
- Borrow operators (`&`) in cyan
- Namespace separators (`::`) in gray

#### C/C++
- Template syntax highlighted
- Scope resolution (`::`) in orange
- References and pointers in cyan
- Function definitions in blue
- Preprocessor macros in yellow

#### TypeScript/JavaScript
- Enum members in red
- Async/await keywords not italicized
- Import aliases in gray
- Type annotations in cyan
- Properties in red

## Color Philosophy

This theme follows a consistent color philosophy across all languages:

- **Purple**: Control flow and declarations (keywords that change program structure)
- **Cyan**: Types and operators (things that define data shape and transformations)
- **Blue**: Callable items (functions, methods, macros)
- **Red**: Data access (properties, fields, attributes)
- **Orange**: Context-specific identifiers (`self`, `this`, module names)
- **Yellow**: Compile-time constants and macros
- **Green**: String literals

## Screenshots

### Python
```python
class DataProcessor:
    def __init__(self, name: str):
        self.name = name  # Properties in red

    def process(self, data: List[int]) -> Dict[str, int]:
        return {f"item_{i}": val for i, val in enumerate(data)}
```

### Rust
```rust
pub struct Server {
    name: String,     // Properties in red
    port: u16,        // Types in cyan
}

impl Server {
    pub fn new(name: String, port: u16) -> Self {
        Self { name, port }
    }
}
```

### TypeScript
```typescript
interface Config {
    name: string;      // Types in cyan
    port: number;
    ssl?: boolean;
}

class Server {
    constructor(private config: Config) {}  // Keywords in purple

    async start(): Promise<void> {          // async not italicized
        console.log(`Starting ${this.config.name}`);
    }
}
```

## Why This Theme?

### Problems with Default Themes
- Inconsistent italicization makes code harder to read
- Rainbow brackets add visual noise
- Properties often not distinguished from variables
- Keywords sometimes too subtle
- CAPS constants not highlighted

### Our Solution
- No italics anywhere - clean, consistent typography
- Uniform bracket colors - less distraction
- Properties always in red - easy to identify object access
- Keywords in bold purple - clear control flow
- CAPS constants highlighted - easy to spot configuration values

## Customization

While this theme is designed to work well out of the box, you can customize it by editing the theme files in:
```
~/.vscode/extensions/claude.claude-one-theme-1.0.0/themes/
```

After editing, reload VS Code to see your changes.

## Technical Details

This theme uses both:
- **Textmate Scopes**: Traditional grammar-based syntax highlighting
- **Semantic Tokens**: Language server-provided semantic information

Semantic tokens take precedence when available, ensuring accurate highlighting even for complex code patterns.

## Contributing

Found a syntax highlighting issue? Please include:
- The programming language
- A code sample showing the issue
- The scope information (use `Developer: Inspect Editor Tokens and Scopes` in VS Code)

## Credits

Based on the One Dark and One Light themes originally from Atom editor, adapted for Zed editor, and now extensively customized for VS Code.

## License

MIT License - feel free to use and modify as you wish.

## Related Documentation

- [CLAUDE.md](./CLAUDE.md) - Detailed technical documentation about theme development and configuration

---

**Enjoy coding with beautiful, precise syntax highlighting!** 🎨
