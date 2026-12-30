# === Stage 18: Недельный отчёт ===
# Project: CoffeeCupping
from datetime import date


def build_weekly_report(cupping_sessions, roast_date):
    """
    Build a weekly cupping report for a given batch.

    Parameters
    ----------
    cupping_sessions : list of dict
        Each dict contains the keys:
        'coffee_name', 'country', 'roast', 'score', 'notes'
    roast_date : date
        The roast date of the batch.

    Returns
    -------
    str
        A text table summarising the batch and its weekly cupping results.
    """
    if not cupping_sessions:
        return "No cupping sessions recorded for this batch."

    total = len(cupping_sessions)
    avg_score = sum(s["score"] for s in cupping_sessions) / total
    best = max(s["score"] for s in cupping_sessions)
    worst = min(s["score"] for s in cupping_sessions)

    lines = []
    lines.append("Weekly Coffee Cupping Report")
    lines.append("=" * 45)
    lines.append(f"Coffee: {cupping_sessions[0]['coffee_name']}")
    lines.append(f"Country: {cupping_sessions[0]['country']}")
    lines.append(f"Roast: {cupping_sessions[0]['roast']}")
    lines.append(f"Roast Date: {roast_date.isoformat()}")
    lines.append("-" * 45)
    lines.append(f"Sessions: {total}")
    lines.append(f"Average Score: {avg_score:.2f}")
    lines.append(f"Best Score: {best}")
    lines.append(f"Worst Score: {worst}")
    lines.append("-" * 45)
    lines.append(f"{'#':<4}{'Coffee':<22}{'Country':<12}{'Score':<8}{'Notes'}")
    lines.append("-" * 45)
    for idx, session in enumerate(cupping_sessions, start=1):
        notes = session["notes"]
        if len(notes) > 28:
            notes = notes[:25] + "..."
        lines.append(
            f"{idx:<4}{session['coffee_name']:<22}"
            f"{session['country']:<12}{session['score']:<8}{notes}"
        )
    lines.append("-" * 45)
    lines.append("")
    lines.append("Notes: subjective tasting observations recorded during cupping.")
    return "\n".join(lines)
