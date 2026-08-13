from datetime import datetime
from app.services.Extension import Extension

def format_requests(responses) -> list[Extension]:
    extensions: list[Extension] = []
    for response in responses.get("responses", []):
        answers = response["answers"]
        assignment = retrieve_value(answers, "00000000")
        deadline = retrieve_value(answers, "00000001")
        reason = retrieve_value(answers, "00000002")
        category = retrieve_value(answers, '00000003')
        name = retrieve_value(answers, '00000004')
        email = response["respondentEmail"]
        date_submitted = response["lastSubmittedTime"]

        extension = Extension(
            email=email,
            name=name,
            assignment=assignment,
            deadline=datetime.fromisoformat(deadline).strftime("%m-%d-%Y %H:%m"),
            category=category,
            reason=reason,
            date_submitted=datetime.fromisoformat(date_submitted).strftime("%m-%d-%Y %H:%m"),
        )
        extensions.append(extension)

    return extensions

def retrieve_value(answers, questionId) -> str:
    return answers[questionId]["textAnswers"]["answers"][0]["value"]