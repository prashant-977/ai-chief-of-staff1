from mcp_server.tools import calculate_score

def analyst_agent(state):
    """
    Analyst agent that evaluates competitors based on features, enterprise capabilities, and risk.
    """
    competitors = state.get("research", {}).get("competitors", [])
    analysis = {}

    for competitor in competitors:
        # Placeholder values for features, enterprise, and risk
        features = 8  # Example feature score
        enterprise = 7  # Example enterprise capability score
        risk = 3  # Example risk score

        score = calculate_score(features, enterprise, risk)

        analysis[competitor] = {
            "capability_score": features,
            "enterprise_score": enterprise,
            "risk_score": risk,
            "overall_score": score,
            "summary": f"{competitor} is evaluated across features, enterprise readiness, and risk factors."
        }

    state["analysis"] = {
        "competitor_analysis": analysis,
        "recommendation": "Use different AI coding assistants based on enterprise needs, governance, modernization, and developer productivity."
    }

    return state
