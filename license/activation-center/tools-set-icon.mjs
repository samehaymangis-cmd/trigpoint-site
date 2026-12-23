/* Sets the exe's icon and version info without wine (resedit, pure JS). */
import * as ResEdit from 'resedit';
import * as PELibrary from 'pe-library';
import { readFileSync, writeFileSync } from 'node:fs';
const [exe, ico] = process.argv.slice(2);
const pe = PELibrary.NtExecutable.from(readFileSync(exe), { ignoreCert: true });
const res = PELibrary.NtExecutableResource.from(pe);
const icon = ResEdit.Data.IconFile.from(readFileSync(ico));
const groups = ResEdit.Resource.IconGroupEntry.fromEntries(res.entries);
const id = groups.length ? groups[0].id : 1, lang = groups.length ? groups[0].lang : 1033;
ResEdit.Resource.IconGroupEntry.replaceIconsForResource(res.entries, id, lang, icon.icons.map(i => i.data));
const vi = ResEdit.Resource.VersionInfo.fromEntries(res.entries)[0] || ResEdit.Resource.VersionInfo.createEmpty();
vi.setFileVersion(1, 0, 0, 0, 1033); vi.setProductVersion(1, 0, 0, 0, 1033);
vi.setStringValues({ lang: 1033, codepage: 1200 }, { CompanyName: 'Trigpoint Studio', FileDescription: 'Trigpoint Activation', ProductName: 'Trigpoint Activation', InternalName: 'Trigpoint Activation', OriginalFilename: 'Trigpoint Activation.exe', LegalCopyright: '© 2026 Trigpoint Studio' });
vi.outputToResourceEntries(res.entries);
res.outputResource(pe);
writeFileSync(exe, Buffer.from(pe.generate()));
console.log('icon + version set:', exe);
