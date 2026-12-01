"# Compatibility proposal\n" + .disposition + "\nRequired: " + (.required|join(", ")) + "\n\n" +
"|Version|Shared capabilities|Missing required|\n|---|---|---|\n" +
([.candidates[] | "|\(.version)|\(.shared|join(", "))|\(.missing|join(", "))|"]|join("\n")) +
"\n\nSelection uses the highest compatible common version. A high common version without a required feature cannot be selected. No downgrade is applied to a running deployment.\n"
