import wordmark from '../assets/wutaghost.svg'

/** The selected A outline inherits the surrounding ink color in either theme.
 *  Keep its accessible name on the enclosing heading or home link. */
export function Wordmark() {
  return <span className="wordmark" aria-hidden style={{ maskImage: `url(${wordmark})`, WebkitMaskImage: `url(${wordmark})` }} />
}
