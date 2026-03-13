def generate_report(briefing):

    html = f"""
    <html>
        <head>
            <title>{briefing.company_name} Briefing</title>
        </head>
        <body>
            <h1>{briefing.company_name} ({briefing.ticker})</h1>

            <h2>Sector</h2>
            <p>{briefing.sector}</p>

            <h2>Analyst</h2>
            <p>{briefing.analyst_name}</p>

            <h2>Summary</h2>
            <p>{briefing.summary}</p>

            <h2>Recommendation</h2>
            <p>{briefing.recommendation}</p>
        </body>
    </html>
    """

    return html