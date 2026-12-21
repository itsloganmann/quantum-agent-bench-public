// The verifier controls the destination. Only a validated round can change.
const destination = new URL(document.querySelector('meta[name="replay"]').content, location.href);
const round = new URL(location.href).searchParams.get('round');
if (round !== null && /^[0-9]{1,5}$/.test(round)) {
  destination.hash = destination.hash.replace(/[0-9]+$/, round);
}
location.replace(destination);
