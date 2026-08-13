import app.services.authorize as authorize
import app.services.google_forms as google_forms
import app.services.format as format
import app.services.database_func as db

def authorization_creds():
    flow = authorize.construct_flow()
    creds = authorize.obtain_creds(flow=flow)

    return creds

def settings(instructor_id: str):
    database = db.DatabaseConnection(instructor_id)
    settings = database.get_instructor()
    database.close()

    return {
        'form_id': settings[1] if settings else 'N/A', 
        'form_url': settings[2] if settings else 'N/A',
        }

def form_extension_requests(creds, form_id, form_url):
    form = google_forms.FormCreator(creds=creds, form_id=form_id, form_url=form_url)
    responses = form.retrieve_form()

    extensions = []
    if responses:
        extensions = format.format_requests(responses=responses)

    return {extension.id: extension for extension in extensions}

def extensions_database(instructor_id, extensions):
    database = db.DatabaseConnection(instructor_id)
    for extension in extensions.values():
        database.insert_ext(extension)
    database.close()

def extensions_session(instructor_id, extensions):
    database = db.DatabaseConnection(instructor_id)
    for id, _, approval, note in database.get_all_exts():
        extensions[id].approved = bool(approval)
        extensions[id].note = note
    database.close()