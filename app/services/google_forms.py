from dataclasses import dataclass
from google.oauth2.credentials import Credentials
from googleapiclient import discovery

@dataclass
class FormData:
    documentTitle: str
    title: str
    description: str
    assignments: list[str]
    categories: list[str]

class FormCreator:
    def __init__(self, creds: Credentials, form_id='N/A', form_url='N/A'):
        self.service = discovery.build('forms', 'v1', credentials=creds)
        self.form_id = form_id
        self.form_url = form_url

    def create_form(self, form_data: FormData):
        form = {
            "info": {
                "title": form_data.title,
                "documentTitle": form_data.documentTitle
            },
        }

        create_result = self.service.forms().create(body=form).execute()
        self.form_id = create_result["formId"]
        self.form_url = create_result["responderUri"]

        update = {
            "includeFormInResponse": True,
            "requests": [
            # Description
            {
                "updateFormInfo": {
                    "info": {
                        "description": form_data.description
                    },
                    "updateMask": "description"
                }
            },
            # Settings
            {
                "updateSettings": {
                    "settings": {
                        "emailCollectionType": 2,
                    },
                    "updateMask": "emailCollectionType"
                }
            },
            # Name Question
            {
                "createItem": {
                    "item": {
                        "title": "What is your name? (Firstname Lastname)",
                        "questionItem": {
                            "question": {
                                "questionId": "00000004",
                                "required": True,
                                "textQuestion": {}
                            }
                        }
                    },
                    "location": {"index": 0}
                }
            },
            # Assignment Question
            {
                "createItem": {
                    "item": {
                        "title": "Which assignment are you requesting an extension for?",
                        "questionItem": {
                            "question": {
                                "questionId": "00000000",
                                "required": True,
                                "choiceQuestion": {
                                    "type": "DROP_DOWN",
                                    "options": [{"value": assignment} for assignment in form_data.assignments]
                                }
                            }
                        }
                    },
                    "location": {"index": 1}
                }
            },
            # Deadline Question
            {
                "createItem": {
                    "item": {
                        "title": "What is the deadline you are requesting for this extension?",
                        "questionItem": {
                            "question": {
                                "questionId": "00000001",
                                "required": True,
                                "dateQuestion": {
                                    "includeYear": True
                                }
                            }
                        }
                    },
                    "location": {"index": 2}
                }
            },
            # Category Question
            {
                "createItem": {
                    "item": {
                        "title": "What is the category for the extension?",
                        "questionItem": {
                            "question": {
                                "questionId": "00000003",
                                "required": True,
                                "choiceQuestion": {
                                    "type": "DROP_DOWN",
                                    "options": [{"value": category} for category in form_data.categories]
                                }
                            }
                        }
                    },
                    "location": {"index": 3}
                }
            },
            # Reason Question
            {
                "createItem": {
                    "item": {
                        "title": "What is the reason for the extension?",
                        "questionItem": {
                            "question": {
                                "questionId": "00000002",
                                "required": True,
                                "textQuestion": {}
                            }
                        }
                    },
                    "location": {"index": 4}
                }
            },
            ]
        }

        form_result = self.service.forms().batchUpdate(formId=create_result["formId"], body=update).execute()
        
        return form_result

    def retrieve_form(self):
        try:
            responses = self.service.forms().responses().list(formId=self.form_id).execute()
            return responses
        except Exception:
            return None