
"""Split the employee handbook into meaningful, section-aware chunks."""

import re


def chunk_handbook(handbook: str) -> list[dict]:
    """
    Divide handbook Markdown into chunks based on its headings.

    Each chunk stores:
    - section: section number, such as 4.2
    - title: section heading
    - content: complete text belonging to that section
    - is_superseded: whether the content belongs to Appendix A
    """

    lines = handbook.splitlines()

    chunks = []
    current_heading = None
    current_content = []
    current_is_superseded = False

    def save_chunk():
        """Save the current section if it contains useful content."""
        if current_heading is None or current_heading.lower() == "contents":
            return

        content = "\n".join(current_content).strip()

        if not content:
            return

        # Extract section number from the heading.
        match = re.match(
            r"^(?P<section>\d+(?:\.\d+)*)\s+",
            current_heading
        )

        section = match.group("section") if match else None

        chunks.append({
            "section": section,
            "title": current_heading,
            "content": content,
            "is_superseded": current_is_superseded
        })

    for line in lines:

        # Detect Markdown headings.
        heading_match = re.match(r"^(#{2,3})\s+(.+)$", line)

        if heading_match:
            heading_level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()

            # A new chapter or subsection starts a new chunk.
            save_chunk()

            current_heading = heading_text
            current_content = []

            # Appendix A contains superseded policies.
            if heading_level == 2:
                current_is_superseded = (
                    heading_text.lower().startswith("appendix a")
                )

            continue

        current_content.append(line)

    # Save the final section.
    save_chunk()

    return chunks
