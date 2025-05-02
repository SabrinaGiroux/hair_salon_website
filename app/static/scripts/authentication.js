//check if all profile fields are filled
checkProfileFields();

function checkProfileFields() {
	let profileComplete = false;
	let profileFormInputs = document.querySelectorAll(".user-profile .profile-form .input-label input");
	profileFormInputs.forEach(input => {
		if(input.value !== "" && input.value != null) {
			profileComplete = true;
		} else {
			profileComplete = false;
		}
	});

	let warningSection = document.querySelector(".user-profile .warning");
	if (profileComplete) {
		warningSection.style.display = "none";
	} else {
		warningSection.style.display = "block";
	}
}