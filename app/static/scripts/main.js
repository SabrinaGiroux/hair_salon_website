import { setupTabs } from './admin.js';
import { toggleStar, checkAppointment } from './report.js';
import { checkPhoneNumber, checkProfileFields } from './authentication.js';


if (window.location.pathname.includes("report")){
	toggleStar()
	if (window.location.pathname.includes("new")){
		checkAppointment()
	}
}

if (window.location.pathname.includes("admin")) {
	setupTabs();
}

if (window.location.pathname.includes("authentication")) {
	
	if (window.location.pathname.includes("profile")) {
		checkProfileFields();
		
		let userProfileForm = document.querySelector(".user-profile .profile-form");
		let userProfileFormBtn = document.querySelector(".user-profile .profile-form input[type='submit']");
		userProfileFormBtn.addEventListener("click", e => {checkPhoneNumber(e, userProfileForm)});
	}
}