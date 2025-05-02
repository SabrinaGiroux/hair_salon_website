import { setupTabs } from './tabs.js';
import { checkProfileFields } from './authentication.js';

if (window.location.pathname.includes("admin")) {
	setupTabs();
}

if (window.location.pathname.includes("login")) {
	checkProfileFields();
}