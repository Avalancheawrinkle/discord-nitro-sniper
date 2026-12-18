# Discord Nitro link redactor

Redact Discord gift codes in a UTF-8 text file before sharing chat exports or logs. Requires Python 3.10 or later.

Create `chat.txt`:

```text
Gift: https://discord.gift/AbCd1234
```

Run:

```console
python entry.py --input chat.txt
```

Output:

```text
Gift: https://discord.gift/[REDACTED]
```

The scanner matches `discord.gift/<code>` and `discord.com/gifts/<code>` case-insensitively. A code contains one or more ASCII letters, digits, underscores, or hyphens. Other text is preserved. The input must be readable UTF-8; read errors are printed to standard error and return exit status 1.

<!-- last-checked: 2026-12-18 -->
