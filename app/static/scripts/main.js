import { setupTabs, sortAdminPanel } from './admin.js';
import { toggleStar, checkAppointment } from './report.js';
import { checkPhoneNumber, checkProfileFields } from './authentication.js';
import { filterAppointments, sortAppointments } from './appointments.js';
import { expandServices, minimizeServices } from './new_appointment.js';
import { apiRequestTabs } from './apiNavigation.js';

import {listenAppointmentMethodSelects} from "./apiAppointments.js";
import { listenUserMethodSelects } from './apiUsers.js';
import { fetchReports } from './apiReports.js';


if (window.location.pathname.includes("report")){
	toggleStar()
	if (window.location.pathname.includes("new")){
		checkAppointment()
	}
}

if (window.location.pathname.includes("admin")) {
	if (window.location.pathname.includes("dashboard")) {
		setupTabs();
		sortAdminPanel();
	}
}

if (window.location.pathname.includes("authentication")) {
	
	if (window.location.pathname.includes("profile")) {
		checkProfileFields();
		
		let userProfileForm = document.querySelector(".user-profile .profile-form");
		let userProfileFormBtn = document.querySelector(".user-profile .profile-form input[type='submit']");
		userProfileFormBtn.addEventListener("click", e => {checkPhoneNumber(e, userProfileForm)});
	}
}

if (window.location.pathname.includes("appointments")) {
	if (!(window.location.pathname.includes("new"))) {
		filterAppointments();
	}
	if (window.location.pathname.includes("new")) {
		let minimizeServicesBtn = document.querySelector(".input-label__services .minimize");
		let expandServicesBtn = document.querySelector(".input-label__services .expand")

		minimizeServicesBtn.addEventListener('click', minimizeServices);
		expandServicesBtn.addEventListener('click', expandServices);
	}
	
	sortAppointments();
}



if (window.location.pathname.includes("api")) {
	apiRequestTabs();
	listenAppointmentMethodSelects();
	listenUserMethodSelects();
	fetchReports()
}