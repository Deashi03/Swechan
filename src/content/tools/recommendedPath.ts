/** Tools and tests only: the committed recommended path as vocabulary knowledge (`checkVocabulary`'s path rule). */
import configJson from '../data/tracks/systems.json';
import orderJson from '../data/tracks/order.json';
import type { ContentRepository } from '../repository';
import { TrackConfig, TrackOrderFile, TrackPath } from '../tracks';
import type { PathKnowledge } from '../vocabularyCheck';
import { pathKnowledge } from './trackOrder';

export function recommendedPathKnowledge(repo: ContentRepository): PathKnowledge {
  const tp = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
  return pathKnowledge(repo, tp.sequence());
}
