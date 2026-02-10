#!/usr/bin/env python3
import re
import sys

def fix_headings(content):
    """Convert bold text to proper markdown headings based on context."""

    lines = content.split('\n')
    result = []

    # Define heading patterns and their levels
    level_1_patterns = [
        r'^\*\*Verifying Behavior with Tests\*\*$',
        r'^\*\*Translating Requirements & Behavior into Code\*\*$',
    ]

    level_2_patterns = [
        r'^\*\*This activity\*\*',
        r'^\*\*AI can help\*\*',
        r'^\*\*Objectives within this Activity\*\*$',
        r'^\*\*What Good Looks Like - Your North Star\*\*$',
        r'^\*\*Try It In Practice\*\*$',
        r'^\*\*Learning Resources\*\*$',
        r'^\*\*Considerations \(Human-in-the-Loop & Risks\)\*\*$',
        r'^\*\*Overall Result:',
        r'^\*\*Example - Using AI in this activity:',
    ]

    level_3_patterns = [
        r'^\*\*Exercise \d+\.\*\*',
        r'^\*\*Highest risks for this activity\*\*$',
        r'^\*\*Human-in-the-loop considerations\*\*$',
        r'^\*\*For deeper guidance',
        r'^## Optional Deepening Exercises$',
    ]

    level_4_patterns = [
        r'^\*\*Goal:\*\*',
        r'^\*\*Provide AI with\*\*$',
        r'^\*\*Exercise\\\*\*$',
        r'^\*\*Rule \(required\)\\\*\*$',
        r'^\*\*Rule \(recommended\)\\\*\*$',
    ]

    for i, line in enumerate(lines):
        # Check for level 1 headings
        matched = False
        for pattern in level_1_patterns:
            if re.match(pattern, line):
                heading_text = re.sub(r'^\*\*|\*\*$', '', line)
                result.append(f'# {heading_text}')
                matched = True
                break

        if matched:
            continue

        # Check for level 2 headings
        for pattern in level_2_patterns:
            if re.match(pattern, line):
                heading_text = re.sub(r'^\*\*|\*\*$', '', line)
                result.append(f'## {heading_text}')
                matched = True
                break

        if matched:
            continue

        # Check for level 3 headings (including existing ### headings)
        for pattern in level_3_patterns:
            if re.match(pattern, line):
                heading_text = re.sub(r'^\*\*|\*\*$', '', line)
                result.append(f'### {heading_text}')
                matched = True
                break

        if matched:
            continue

        # Check for level 4 headings
        for pattern in level_4_patterns:
            if re.match(pattern, line):
                heading_text = re.sub(r'^\*\*|\*\*$', '', line)
                result.append(f'#### {heading_text}')
                matched = True
                break

        if matched:
            continue

        # Keep the line as is
        result.append(line)

    return '\n'.join(result)

if __name__ == '__main__':
    input_file = sys.argv[1]
    output_file = sys.argv[2]

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    fixed_content = fix_headings(content)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(fixed_content)

    print(f"Fixed headings in {input_file} -> {output_file}")
