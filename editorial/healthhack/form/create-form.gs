/**
 * Health Hack 2027: participant application (simple, one page).
 * How to use:
 *   1. Open https://script.google.com while signed in to the Google account that should own the form.
 *   2. New project, delete the sample code, paste this whole file, save.
 *   3. Choose the function createHealthHackForm and press Run. Allow the permissions it asks for.
 *   4. Open the Execution log: it prints the link to share and the link to edit.
 */
function createHealthHackForm() {
  var form = FormApp.create('Health Hack 2027 · Application');
  form.setDescription(
    'An overnight healthcare innovation sprint at the 39th Kerala Science Congress, organised by KSCSTE and the Kerala Biotechnology Commission, Government of Keralam. ' +
    'St. Joseph\'s College, Devagiri, Kozhikode, 5:30 PM on 29 January to about 7:30 AM on 30 January 2027.\n\n' +
    'Who can apply: students (UG, PG, PhD) and professionals from core sciences, healthcare, management, design, engineering and electronics.\n\n' +
    '50 seats, mixed teams drawn at random on the night. Cash prizes: ₹7,000, ₹5,000 and ₹3,000.\n\n' +
    'After the night: influencing health policy, incubation, prototype to pilot, and ecosystem support.\n\n' +
    'Applications close 15 January 2027. Questions: +91 94005 13128.'
  );
  form.setConfirmationMessage('Thank you for applying to Health Hack 2027. We\'ll call selected participants after 15 January.');

  form.addTextItem().setTitle('Full name').setRequired(true);
  form.addTextItem().setTitle('Mobile number (WhatsApp)').setRequired(true);
  form.addTextItem().setTitle('Email')
    .setValidation(FormApp.createTextValidation().requireTextIsEmail().build()).setRequired(true);
  form.addTextItem().setTitle('Institution or organisation').setRequired(true);
  form.addMultipleChoiceItem().setTitle('You are a')
    .setChoiceValues(['UG student', 'PG student', 'PhD scholar', 'Professional']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Your field')
    .setChoiceValues(['Core sciences', 'Healthcare', 'Management', 'Design', 'Engineering', 'Electronics'])
    .showOtherOption(true).setRequired(true);
  form.addCheckboxItem().setTitle('Your core skills (tick all that apply)')
    .setChoiceValues([
      'Electronics / IoT',
      'Vibe coding (I have an active paid AI tool subscription)',
      'Programming / app development',
      'Hardware prototyping / 3D printing',
      'Clinical knowledge',
      'Planning & policy',
      'Design (UI/UX, product, graphics)',
      'Research & data analysis',
      'Business & management',
      'Communication & storytelling'])
    .showOtherOption(true).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Which domain interests you most?')
    .setChoiceValues(['Geriatric and chronic care', 'Medication safety', 'Maternal and child health', 'Infectious disease', 'Any'])
    .setRequired(true);
  form.addParagraphTextItem().setTitle('What can you bring to a mixed team? A skill, a tool or something you\'ve built.').setRequired(true);
  form.addParagraphTextItem().setTitle('A healthcare problem you\'ve seen that needs solving (optional)');
  form.addMultipleChoiceItem().setTitle('Can you stay overnight, 5:30 PM on 29 Jan to about 7:30 AM on 30 Jan?')
    .setChoiceValues(['Yes', 'No']).setRequired(true);
  form.addCheckboxItem().setTitle('I agree')
    .setChoiceValues(['I won\'t use real patient data; credit is shared by my team; I\'m happy to be photographed and to have our work used, with credit, in the Health Hack white paper.'])
    .setRequired(true);

  Logger.log('Share this link: ' + form.getPublishedUrl());
  Logger.log('Edit the form here: ' + form.getEditUrl());
}
