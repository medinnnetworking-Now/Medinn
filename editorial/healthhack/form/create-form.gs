/**
 * Health Hack 2027: participant application.
 * How to use:
 *   1. Open https://script.google.com while signed in to the Google account that should own the form.
 *   2. New project, delete the sample code, paste this whole file, save.
 *   3. Choose the function createHealthHackForm and press Run. Allow the permissions it asks for.
 *   4. Open View > Logs (or Execution log): it prints the link to share and the link to edit.
 * The form is created in your Google Drive. Responses can be linked to a Sheet from the form's Responses tab.
 */
function createHealthHackForm() {
  var form = FormApp.create('Health Hack 2027 · Participant application');
  form.setDescription(
    'An overnight healthcare innovation sprint at the 39th Kerala Science Congress, organised by KSCSTE, Government of Kerala. ' +
    'Venue: ' +
    'St. Joseph\'s College, Devagiri, Kozhikode. From 5:30 PM on 29 January to about 7:30 AM on 30 January 2027.\n\n' +
    'Who can apply: students (UG, PG, PhD) and professionals from core sciences, healthcare, management, design, engineering and electronics.\n\n' +
    '50 seats. Teams are drawn at random on the night, so every team mixes disciplines. ' +
    'Four domains: geriatric and chronic care; medication management and patient safety; ' +
    'maternal, newborn and child health; infectious disease prevention and preparedness.\n\n' +
    'Cash prizes for the top three teams: ₹7,000, ₹5,000 and ₹3,000.\n\n' +
    'After the night: the strongest ideas are taken forward towards influencing health policy, incubation, prototype to pilot, and ecosystem support.\n\n' +
    'Applications close on 15 January 2027. Selected participants will be contacted by phone.\n\n' +
    'Curated by Dr. Sidharth Narayanan (Medinn) with TinkerHub and IEDC CMC. Questions: +91 94005 13128.'
  );
  form.setProgressBar(true);
  form.setConfirmationMessage('Thank you for applying to Health Hack 2027. We will contact selected participants by phone after 15 January.');

  var email = FormApp.createTextValidation().requireTextIsEmail().build();

  // SECTION 01
  form.addSectionHeaderItem().setTitle('01 · About you');
  form.addTextItem().setTitle('Full name').setRequired(true);
  form.addTextItem().setTitle('Email address').setValidation(email).setRequired(true);
  form.addTextItem().setTitle('Mobile number (WhatsApp, if possible)').setRequired(true);
  form.addTextItem().setTitle('Institution or organisation').setRequired(true);
  form.addTextItem().setTitle('Year of study or professional designation').setRequired(true);
  form.addTextItem().setTitle('City or district').setRequired(true);

  // SECTION 02
  form.addPageBreakItem().setTitle('02 · Background and expertise');
  form.addMultipleChoiceItem().setTitle('Primary background')
    .setChoiceValues(['Medicine / healthcare', 'Engineering', 'Computer science / IT', 'Core sciences',
      'Pharmacy', 'Design / UI / UX', 'Business / management', 'Public health'])
    .showOtherOption(true).setRequired(true);
  form.addCheckboxItem().setTitle('Your strongest areas (choose all that apply)')
    .setChoiceValues(['Clinical knowledge', 'Electronics / IoT', 'Programming', 'AI / machine learning',
      'Data science', 'Hardware prototyping', 'Research and literature review', 'Product design',
      'Communication and presentation', 'Project management', 'Business development', 'Public health'])
    .showOtherOption(true).setRequired(true);

  // SECTION 03
  form.addPageBreakItem().setTitle('03 · Tools and resources');
  form.addCheckboxItem().setTitle('Which tools can you use on your own? (choose all that apply)')
    .setChoiceValues(['Arduino / ESP32 / Raspberry Pi', 'Sensors and electronic components', 'CAD / 3D modelling',
      'Python / JavaScript / another programming language', 'App development platforms', 'Web development',
      'Databases', 'AI-assisted coding', 'LLM and API integration', 'UI/UX and prototyping tools',
      'Data analysis and visualisation', 'Video and graphic design', 'None of these yet'])
    .showOtherOption(true);
  form.addParagraphTextItem().setTitle('Which AI tools have you used, if any?')
    .setHelpText('For example ChatGPT, Claude, Gemini, Cursor, Lovable, Bolt, Replit or GitHub Copilot.');
  form.addParagraphTextItem().setTitle('What hardware, software, equipment or lab resources can you access?');
  form.addMultipleChoiceItem().setTitle('Can you bring any equipment or tools to the event?')
    .setChoiceValues(['Yes', 'No', 'Possibly, to be confirmed']).setRequired(true);

  // SECTION 04
  form.addPageBreakItem().setTitle('04 · Contribution and problem-solving')
    .setHelpText('These answers matter most in selection. Short and specific is best.');
  form.addParagraphTextItem().setTitle('What would you bring to a team of people from other disciplines?').setRequired(true);
  form.addParagraphTextItem().setTitle('Describe a project, prototype, research work or problem you have worked on.').setRequired(true);
  form.addParagraphTextItem().setTitle('Describe a healthcare problem you have seen that you think needs solving.').setRequired(true);
  form.addMultipleChoiceItem().setTitle('Which domain interests you most?')
    .setChoiceValues(['Geriatric and chronic care', 'Medication management and patient safety',
      'Maternal, newborn and child health', 'Infectious disease prevention and preparedness', 'Any of them'])
    .setRequired(true);
  form.addCheckboxItem().setTitle('What would you be most comfortable contributing to? (choose all that apply)')
    .setChoiceValues(['A device', 'Software', 'An AI application', 'A workflow or process change', 'Research'])
    .showOtherOption(true).setRequired(true);

  // SECTION 05
  form.addPageBreakItem().setTitle('05 · Participation and consent');
  form.addMultipleChoiceItem().setTitle('Can you stay through the night, from 5:30 PM on 29 January to about 7:30 AM on 30 January?')
    .setChoiceValues(['Yes', 'No']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Teams are drawn at random on the night, by name slips, so every team mixes disciplines. Are you happy to be placed this way?')
    .setChoiceValues(['Yes', 'No']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Will you help document your team\'s work (notes, photos, a one-page brief)?')
    .setChoiceValues(['Yes', 'No']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Do you consent to being photographed and filmed at the event?')
    .setChoiceValues(['Yes', 'No, please leave me out of photos and video']).setRequired(true);
  form.addCheckboxItem().setTitle('I agree that')
    .setChoiceValues([
      'I will not use real patient data, records, photos or names during the event',
      'Credit for my team\'s work is shared by all its members',
      'Ownership and intellectual property of team work will be agreed among the team and the organisers before any commercial use',
      'Organisers may use the team\'s outputs, with credit, in the Health Hack white paper'])
    .setValidation(FormApp.createCheckboxValidation().requireSelectExactly(4).build())
    .setRequired(true);
  form.addTextItem().setTitle('Emergency contact: name and phone number').setRequired(true);

  Logger.log('Share this link: ' + form.getPublishedUrl());
  Logger.log('Edit the form here: ' + form.getEditUrl());
}
