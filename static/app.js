// Client-side file checks. The server validates again.
const ALLOWED = /\.(pdf|png|jpe?g)$/i;
const MAX_BYTES = 5 * 1024 * 1024;

document.querySelector('form[enctype]')?.addEventListener('submit', (event) => {
  const files = [...event.target.querySelectorAll('input[type=file]')]
    .flatMap((input) => [...input.files]);
  let problem = '';
  if (!files.length) problem = 'Choose at least one file.';
  else if (files.some((f) => !ALLOWED.test(f.name))) problem = 'Only PDF, PNG or JPEG files are allowed.';
  else if (files.reduce((sum, f) => sum + f.size, 0) >= MAX_BYTES) problem = 'Files must total under 5 MB.';
  if (problem) {
    event.preventDefault();
    alert(problem);
  }
});
