import json

def main(assessment: dict) -> dict:
    results = []
    seen_ids = set()
    for item in assessment["risk_assessments"]:
        hazard_id = item["hazard_id"]
        likelihood = item["likelihood"]
        severity = item["severity"]
        if type(likelihood) is not int or likelihood not in [1, 2, 3]:
            raise ValueError(f"{hazard_id}: 발생 가능성 점수 오류")
        if type(severity) is not int or severity not in [1, 2, 3]:
            raise ValueError(f"{hazard_id}: 중대성 점수 오류")
        if hazard_id in seen_ids:
            raise ValueError(f"{hazard_id}: 위험요인 ID 중복")
        seen_ids.add(hazard_id)
        risk_score = likelihood * severity
        if risk_score >= 6:
            risk_level = "높음"
        elif risk_score >= 3:
            risk_level = "보통"
        else:
            risk_level = "낮음"
        result = dict(item)
        result["risk_score"] = risk_score
        result["risk_level"] = risk_level
        results.append(result)
    if not results:
        raise ValueError("위험성 평가 결과가 없습니다.")
    return {"risk_results": results,
            "risk_results_text": json.dumps(results, ensure_ascii=False, indent=2)}