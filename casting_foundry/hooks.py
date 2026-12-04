# -*- coding: utf-8 -*-

app_name = "Casting Foundry"
app_title = "Casting Foundry"
app_publisher = "Kunalgadgi"
app_description = "Foundry Management Module for ERPNext"
app_icon = "octicon octicon-file-code"
app_color = "grey"
app_email = "gadgikunal202@gmail.com"
app_license = "MIT"

# Includes in <head>
# include_js = []
# include_css = []
# include_js = {"desk": "js/my_file.js"}
# include_css = {"desk": "css/my_file.css"}

# Home Pages
# application_home_page = "desk"
# website_generators = []

# Installation
# before_install = "casting_foundry.install.before_install"
# after_install = "casting_foundry.install.after_install"

# Desk Pages
# desk_pages = ["casting_foundry.page.casting_foundry_page.casting_foundry_page"]

# DocTypes
doc_events = {
	"foundry_heat": {
		"on_update": "casting_foundry.api.on_heat_update"
	},
	"foundry_plan_set": {
		"on_update": "casting_foundry.api.on_plan_set_update"
	},
	"foundry_production_allocation": {
		"on_update": "casting_foundry.api.on_production_allocation_update"
	}
}

# Website Routes
# website_route_rules = [
# 	{"from_route": "/casting-foundry", "to_route": "casting_foundry.page.casting_foundry_page.casting_foundry_page"}
# ]

# Permissions
# permission_query_functions = {
# 	"DocType": "casting_foundry.permissions.check_permission"
# }

# Report Generators
# report_generators = []

# Scheduled Tasks
# scheduler_events = {
# 	"cron": {
# 		"*/10 * * * *": [
# 			"casting_foundry.tasks.update_status"
# 		]
# 	}
# }

# DocType Class
# doc_class_module = {
# 	"DocType": "casting_foundry.doctype.doctype.doctype"
# }

# Overriding Whitelisted Methods
# whitelisted_methods = {
# 	"casting_foundry.api.some_method": "casting_foundry.api.some_method"
# }

# Jinja
# jinja = {
# 	"methods": [
# 		"casting_foundry.utils.some_method"
# 	}
# }

# Error Handlers
# error_handlers = {
# 	"casting_foundry.errors.error": "casting_foundry.errors.handler"
# }

# Modules
modules = [
	"casting_foundry.doctype",
	"casting_foundry.page",
	"casting_foundry.report",
]

# Notification Config
# notification_config = "casting_foundry.notifications.get_notification_config"

# Serial No
# serial_no_auto_code = "casting_foundry.utils.get_serial_no"
