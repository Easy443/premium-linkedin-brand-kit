// One place for every link on the site. Paste her booking link into BOOKING_URL
// and every "Book a call" button updates.
export const BOOKING_URL = ''; // e.g. 'https://calendly.com/kaotharoladosu/intro'
export const LINKEDIN_URL = 'https://www.linkedin.com/in/kaotharoladosu/';
export const EMAIL = ''; // e.g. 'hello@kaotharoladosu.com'

// Until the booking link exists, buttons open her LinkedIn so nobody hits a dead end.
export const CTA_URL = BOOKING_URL || LINKEDIN_URL;
