{
    "name": "Appointment Booking",
    "summary": "Manage appointment bookings and scheduling",
    "version": "18.0.1.0.0",

    "description": """
        Appointment Booking
        ===================
        Manage appointment bookings and scheduling including:
        - Appointment Date
        - Appointment Time
        - Customer Name
        - Service Type
        - Staff Member
    """,

    "category": "Services",
    "license": "AGPL-3",
    "author": "sami Tech",
    "website": "https://www.odoo.com",

    "depends": ["base","mail" ,"website"],

    "data": [
        "security/ir.model.access.csv",
        "data/sequence_data.xml",
        "data/mail_template.xml",
        "views/appointment_booking.xml",
        "views/menus.xml",
    ],

    "images": [
         "static/description/icon.png",
    ],

    "installable": True,
    "application": True,
    "auto_install": False,

}