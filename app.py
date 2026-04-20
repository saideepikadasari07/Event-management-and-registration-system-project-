from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

events = {
    "Marriage": [
        "Haldi", "Mehndi", "Sangeeth", "Reception",
        "Pre Wedding Shoot", "Destination Wedding", "Traditional Wedding"
    ],
    "Birthday": [
        "Pre Birthday Shoot", "Decoration", "Catering",
        "Photoshoot", "Cake Ideas"
    ],
    "College Fest": [
        "Heavy Decoration", "Simple Decoration",
        "Promo Videos", "Flash Mob"
    ],
    "House Warming": [
        "Flower Decoration", "Catering",
        "Drinks", "Return Gifts"
    ],
    "Cradle Ceremony": [
        "Cradle Decoration", "Name Reveal", "Theme Decoration"
    ],
    "Engagement": [
        "Destination Engagement", "Sky Ring Ceremony",
        "Traditional Engagement"
    ]
}

services_list = [
    "Food", "Sweets", "Drinks", "Return Gifts",
    "Invitation Cards", "Photography", "DJ", "Decoration"
]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        return redirect(url_for("events_page", username=name))
    return render_template("index.html")


@app.route("/events/<username>", methods=["GET", "POST"])
def events_page(username):
    if request.method == "POST":
        event = request.form.get("event")
        return redirect(url_for("services_page", username=username, event=event))
    return render_template("events.html", username=username, events=events)


@app.route("/services/<username>/<event>", methods=["GET", "POST"])
def services_page(username, event):
    sub_events = events.get(event, [])
    if request.method == "POST":
        return redirect(url_for("contact_page", username=username, event=event))
    return render_template("services.html",
                           username=username,
                           event=event,
                           sub_events=sub_events,
                           services=services_list)


@app.route("/contact/<username>/<event>", methods=["GET", "POST"])
def contact_page(username, event):
    if request.method == "POST":
        return redirect(url_for("success", username=username))
    return render_template("contact.html", username=username)


@app.route("/success/<username>")
def success(username):
    return render_template("success.html", username=username)


if __name__ == "__main__":
    app.run(debug=True)