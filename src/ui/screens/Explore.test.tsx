import { cleanup, fireEvent, render, screen, within } from '@testing-library/react';
import { DictionarySheetProvider } from '../dictionary/DictionarySheet';
import { setupTestEnv } from '../../test/helpers';
import { CatalogModuleView, Explore, SEARCH_PAGE_SIZE } from './Explore';

// From 0.66 every catalog entry is published. The planned-entry tests remove the links of Naturupplevelser & reseliv
// (R08-A06) from the published mapping, so that topic group is shown as planned in this test file only.
vi.mock('../../content/data/catalog/publishedMapping.json', async (importOriginal) => {
  const m = (await importOriginal()) as { default: { links: { catalogId: string }[] } };
  return { default: { ...m.default, links: m.default.links.filter((l) => !l.catalogId.startsWith('SWC-KUL-06-')) } };
});

const wrap = (ui: React.ReactNode) => render(<DictionarySheetProvider>{ui}</DictionarySheetProvider>);
const choices = async () => within(await screen.findByRole('list', { name: 'Val' })).getAllByRole('listitem');

describe('Kurser (catalog navigation)', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('root shows the eight real areas and no "all modules" list', async () => {
    wrap(<Explore />);
    // 1.17.1: the stigar come first; the areas are behind "Ämnen och Min kö".
    fireEvent.click(await screen.findByRole('button', { name: 'Ämnen och Min kö' }));
    const items = await choices();
    expect(items.length).toBe(8);
    expect(items[0]).toHaveTextContent('Vardag & hem');
    expect(screen.queryByText(/Alla moduler/)).toBeNull();
  });

  it('an area shows only its topic groups; older lessons sit inside their topic group (8 choices)', async () => {
    wrap(<Explore categoryId="R04-A02" />);
    expect((await choices()).length).toBe(6);
    expect(screen.queryByText('Medeltida slott och belägringar')).toBeNull();
    cleanup();
    wrap(<Explore categoryId="R04-A02-T02" />);
    expect((await choices()).length).toBe(7); // 1.13: the original module (now a ten-word module of Fördjupning) + six more
    expect(screen.getByText('Vapen, stormning och svält')).toBeInTheDocument();
  });

  it('a topic group lists its planned modules, clearly marked and not startable', async () => {
    wrap(<Explore categoryId="R08-A06-T01" />);
    const items = await choices();
    // 1.13: three entries are merged into ten-word modules of Vardag 3, and one of them (Karta och kompass) sits here
    expect(items.length).toBe(5);
    expect(screen.getAllByText('Planerad').length).toBeGreaterThanOrEqual(4);
    expect(screen.getByText('Vandringsutrustning')).toBeInTheDocument();
    expect(screen.queryByRole('button', { name: /Starta|Börja/ })).toBeNull();
  });

  it('a planned module has an information view without a start button', async () => {
    wrap(<CatalogModuleView id="SWC-KUL-06-01-01" />);
    expect(await screen.findByText('Vandringsutrustning')).toBeInTheDocument();
    expect(screen.getByText(/inte färdig än/)).toBeInTheDocument();
    expect(screen.queryByRole('button', { name: /Starta|Börja/ })).toBeNull();
    expect(screen.queryByRole('link', { name: /Starta|Börja/ })).toBeNull();
  });

  it('search results are typed and paginated (max 8 per page)', async () => {
    wrap(<Explore />);
    // 1.18.1: on the stigar the search is a tool in the band.
    const tool = screen.queryByRole('button', { name: 'Sök moduler, ämnen och ord' });
    if (tool) fireEvent.click(tool);
    fireEvent.change(await screen.findByLabelText('Global sökning'), { target: { value: 'och' } });
    const planned = await screen.findByRole('region', { name: 'Planerade moduler' });
    expect(within(planned).getAllByRole('listitem').length).toBe(SEARCH_PAGE_SIZE);
    expect(within(planned).getByText(/Sida 1 av/)).toBeInTheDocument();
    fireEvent.click(within(planned).getByRole('button', { name: /Nästa/ }));
    expect(within(planned).getByText(/Sida 2 av/)).toBeInTheDocument();
  });
});
