def combine_text(row) -> str:
    return (
        f"Description: {row.get('Description', '')} | "
        f"Work Notes: {row.get('Work Notes', '')} | "
        f"Additional Comments: {row.get('Additional Comments', '')}"
    )