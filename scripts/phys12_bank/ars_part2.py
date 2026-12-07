"""
Additional Assertion-Reason (AR) Questions for CBSE Class 12 Physics (Code 042) — 90 Items
Combined with ars_all.py to guarantee >= 170 unique AR items across all 14 chapters.
"""

from .phys_helpers import (
    P_EL1, P_EL2, P_CUR, P_MAG1, P_MAG2, P_EMI, P_AC, P_EMW,
    P_RAY, P_WAVE, P_DUAL, P_ATOM, P_NUC, P_SEMI,
    ar,
)


def get_ars_part2():
    data = [
        # Electrostatics (12)
        ("Coulomb's law of electrostatics is analogous to Newton's law of gravitation, except electrostatic force can be both attractive and repulsive.", "Electric charge exists in two opposite polarities (+ and -), whereas gravitational mass is always positive.", P_EL1, 0, "Like charges repel, unlike charges attract."),
        ("The electric field due to an infinitely large plane sheet of charge is independent of distance from the sheet.", "The electric field E = σ / (2ε0) contains no distance variable r.", P_EL1, 0, "Uniform parallel field lines."),
        ("A metallic shield protects sensitive instruments from external electrostatic fields.", "Inside a hollow conductor in electrostatic equilibrium, the electric field is zero regardless of external charges.", P_EL1, 0, "Electrostatic shielding."),
        ("When a capacitor remains connected to a battery and a dielectric slab is inserted, the charge on the plates remains constant.", "With the battery connected, potential difference V stays constant while capacitance C increases to KC, increasing Q = KCV.", P_EL2, 3, "A is false (charge increases K times); R is true."),
        ("Equipotential surfaces are closer together in regions of strong electric field.", "From E = -dV/dr, for a fixed potential difference dV, spacing dr is inversely proportional to E.", P_EL2, 0, "Stronger E means smaller spacing dr."),
        ("Potential energy of two like charges increases when they are brought closer together.", "External positive work must be done against their mutual electrostatic repulsion.", P_EL2, 0, "Work done is stored as positive potential energy."),
        ("A dielectric reduces the effective electric field inside a parallel-plate capacitor.", "Polarisation of the dielectric creates an internal induced electric field opposing the applied external field.", P_EL2, 0, "E_net = E0 - E_p = E0 / K."),
        ("In a series combination of capacitors, the same charge appears on each capacitor.", "By charge conservation, induced charges on connected inner plates must be equal and opposite.", P_EL2, 0, "Q is identical on every series capacitor."),
        ("Electric flux is a vector quantity.", "Electric flux Φ_E = E · A is the dot product of electric field vector and area vector.", P_EL1, 3, "A is false (flux is a scalar quantity); R is true."),
        ("Two concentric spheres enclose charges q and 2q. The ratio of flux through the outer sphere to the inner sphere is 3 : 1.", "Total charge enclosed by the outer sphere is q + 2q = 3q.", P_EL1, 0, "Φ_outer / Φ_inner = 3q / q = 3 : 1."),
        ("An electric dipole in uniform electric field is in unstable equilibrium when dipole moment is antiparallel to the field.", "At θ = 180°, potential energy U = -pE cos180° = +pE is maximum.", P_EL1, 0, "Any slight tilt produces a restoring torque away from 180°."),
        ("Capacity of a spherical conductor increases with increase in its radius.", "For an isolated sphere of radius R, capacitance C = 4πε0 R.", P_EL2, 0, "Directly proportional to radius."),

        # Current Electricity (10)
        ("Ohm's law is not a universal law of nature.", "Non-ohmic devices such as p-n junction diodes and vacuum tubes show non-linear V–I relationships.", P_CUR, 0, "Only ohmic conductors satisfy V ∝ I at constant T."),
        ("Two electric bulbs of 40 W and 100 W rated at 220 V are connected in parallel across 220 V; the 100 W bulb glows brighter.", "In parallel, both get the same 220 V supply, and the 100 W bulb draws more current due to its lower resistance.", P_CUR, 0, "P = V²/R is larger for smaller R."),
        ("A cell delivers maximum power to an external load when load resistance equals internal resistance.", "Power P = E² R / (R + r)² attains its maximum value E²/(4r) when dP/dR = 0, i.e., R = r.", P_CUR, 0, "Maximum power transfer condition."),
        ("When a metallic wire is heated, its drift velocity increases.", "Higher temperature increases lattice vibrations, decreasing relaxation time τ and hence decreasing drift velocity v_d = eEτ/m.", P_CUR, 3, "A is false (drift velocity decreases on heating); R is true."),
        ("Connecting wires in laboratory circuits are made of thick copper.", "Copper has very low resistivity and larger cross-sectional area further minimises unwanted wire resistance.", P_CUR, 0, "R = ρl/A is minimised."),
        ("The EMF of a cell depends on the size of the electrodes and the distance between them.", "EMF is determined by the chemical nature of electrodes and electrolyte concentration, whereas internal resistance depends on size and separation.", P_CUR, 3, "A is false; R is true."),
        ("Heating elements of electric irons and toasters are made of nichrome.", "Nichrome has high resistivity, high melting point, and does not oxidise readily when red hot.", P_CUR, 0, "Ideal properties for Joule heating."),
        ("In a Wheatstone bridge, if the galvanometer shows zero deflection, no current flows through the bridge arms.", "At null point, potentials at the two galvanometer junctions are equal, so zero current flows through the galvanometer while current continues through the four arms.", P_CUR, 3, "A is false; R is true."),
        ("Superconductors have zero electrical resistivity below their critical temperature.", "Current induced in a superconducting ring can persist indefinitely without an external EMF source.", P_CUR, 1, "Both A and R are true."),
        ("The slope of the V versus I graph for an ohmic conductor equals its conductance.", "According to Ohm's law V = I R, the slope dV/dI equals resistance R.", P_CUR, 3, "A is false (slope of V vs I is resistance R, not conductance 1/R); R is true."),

        # Magnetism (14)
        ("A stationary charge placed in a uniform magnetic field experiences no force.", "Magnetic Lorentz force F = q(v × B) vanishes when velocity v = 0.", P_MAG1, 0, "Only moving charges experience magnetic force."),
        ("The magnetic field at the centre of a circular current loop is doubled if both its radius and current are doubled.", "B = μ0 I / (2R); doubling both I and R leaves B unchanged.", P_MAG1, 3, "A is false (B stays unchanged); R is true."),
        ("An ammeter always reads slightly less than the actual current in a circuit.", "Connecting a real ammeter of small non-zero resistance in series slightly increases total circuit resistance.", P_MAG1, 0, "Slight increase in R lowers current slightly."),
        ("A voltmeter always reads slightly less than the true potential difference across a resistor.", "A real voltmeter of finite resistance draws a small current in parallel, reducing the potential drop across the resistor.", P_MAG1, 0, "Only an ideal voltmeter (R = ∞) reads exact voltage."),
        ("Magnetic field lines are always closed continuous loops.", "There are no isolated magnetic monopoles where magnetic field lines could start or terminate.", P_MAG2, 0, "No magnetic monopoles exist."),
        ("Paramagnetic materials move from weaker to stronger regions of a non-uniform magnetic field.", "Paramagnetic materials have small positive susceptibility (χ > 0) and align weakly along the external field.", P_MAG2, 0, "Positive χ attracts toward stronger B."),
        ("Diamagnetic susceptibility decreases rapidly with increasing temperature.", "Diamagnetism arises from induced orbital motion of paired electrons and is independent of temperature.", P_MAG2, 3, "A is false; R is true."),
        ("When a bar magnet is cut into two equal halves transverse to its axis, the pole strength of each piece remains unchanged.", "Pole strength depends on the cross-sectional area and magnetisation, not on the length of the magnet.", P_MAG2, 0, "Transverse cut halves length while preserving pole strength."),
        ("The net magnetic force on any closed current loop in a uniform magnetic field is always zero.", "Vector sum of displacements ∮ dl around any closed loop is zero, so F = I (∮ dl) × B = 0.", P_MAG1, 0, "Closed loop experiences zero net force, though torque may be non-zero."),
        ("A charged particle entering perpendicular to a uniform magnetic field traces a circular path whose radius is independent of its speed.", "Radius r = mv / (qB) is directly proportional to speed v, whereas time period T = 2πm/(qB) is independent of v.", P_MAG1, 3, "A is false (radius is proportional to v); R is true."),
        ("A toroid has practically zero magnetic field outside its core.", "An Amperian loop outside the toroid encloses equal and opposite currents, giving zero net enclosed current.", P_MAG1, 0, "I_enc = 0 outside toroid."),
        ("Ferromagnetic substances show hysteresis.", "Domain walls do not return reversibly to their original positions when the magnetising field is removed.", P_MAG2, 0, "Irreversible domain motion causes lag (hysteresis)."),
        ("If a charged particle enters a uniform magnetic field at an angle of 45°, its path is a helix.", "The parallel velocity component moves it linearly along B while the perpendicular component produces circular motion.", P_MAG1, 0, "Combined circular + linear motion forms a helix."),
        ("In a moving coil galvanometer, phosphor-bronze is used for the suspension strip.", "Phosphor-bronze has low torsional constant (high sensitivity), high tensile strength, and is non-magnetic.", P_MAG1, 0, "Ideal mechanical and magnetic properties."),

        # EMI, AC, EM Waves (16)
        ("When a magnet is dropped vertically through a thick copper ring, its acceleration is less than g.", "By Lenz's law, induced eddy currents in the copper ring oppose the downward motion of the magnet.", P_EMI, 0, "Opposing magnetic force reduces net downward acceleration."),
        ("Induced EMF is produced in a coil even if magnetic flux through it is zero at an instant, provided the flux is changing at that instant.", "According to Faraday's law, |ε| = dΦ_B / dt depends on the rate of change of flux, not its instantaneous value.", P_EMI, 0, "For Φ = Φ0 cos(ωt), ε is maximum when Φ = 0."),
        ("A metallic bird sitting on a high-voltage live wire does not get electrocuted, whereas a person touching the wire while standing on the ground does.", "No potential difference exists between the bird's two feet on the same wire, whereas touching ground creates a huge potential difference.", P_CUR, 0, "Current flows only when ΔV ≠ 0."),
        ("In a purely resistive AC circuit, power factor is unity.", "Voltage and current are in phase (φ = 0°), so cosφ = 1.", P_AC, 0, "Maximum power transfer."),
        ("Capacitors block DC and allow AC to pass easily.", "Capacitive reactance X_C = 1 / (2πfC) becomes infinite for DC (f = 0) and decreases as frequency f increases.", P_AC, 0, "Inverse frequency dependence."),
        ("At frequencies above the resonant frequency in a series LCR circuit, the circuit behaves predominantly inductively.", "Above ω0, inductive reactance X_L > X_C, so applied voltage leads the current.", P_AC, 0, "X_L = ωL dominates at high ω."),
        ("At frequencies below the resonant frequency in a series LCR circuit, current leads the applied voltage.", "Below ω0, X_C > X_L, making the circuit predominantly capacitive.", P_AC, 0, "X_C = 1/(ωC) dominates at low ω."),
        ("A step-up transformer violates the law of conservation of energy because output voltage exceeds input voltage.", "In an ideal step-up transformer, secondary current decreases in the same ratio as voltage increases, keeping power V_p I_p = V_s I_s constant.", P_AC, 3, "A is false; R is true."),
        ("Quality factor Q of a series LCR circuit measures the sharpness of resonance.", "Higher Q (smaller R or larger L/C ratio) produces a narrower, taller resonance peak.", P_AC, 0, "Q = (1/R)√(L/C)."),
        ("Gamma rays have greater penetrating power than X-rays.", "Gamma rays have shorter wavelengths and higher photon energies than X-rays.", P_EMW, 0, "Higher energy gives deeper penetration."),
        ("Ozone layer depletion increases human exposure to harmful UV radiation.", "Stratospheric ozone absorbs solar ultraviolet rays in the 200–310 nm range.", P_EMW, 0, "Ozone shields Earth from UV-B/UV-C."),
        ("Radio waves are diffracted around buildings whereas light waves cast sharp shadows.", "Radio waves have wavelengths of metres, comparable to building sizes, whereas light wavelengths are ~500 nm.", P_EMW, 0, "Diffraction requires λ ~ obstacle size."),
        ("Speed of all electromagnetic waves in vacuum is the same (~3 × 10⁸ m s⁻¹).", "In vacuum, speed c = 1 / √(μ0 ε0) is independent of wavelength and frequency.", P_EMW, 0, "Non-dispersive vacuum."),
        ("Electromagnetic waves exert radiation pressure on surfaces they strike.", "Electromagnetic waves carry both energy U and linear momentum p = U / c.", P_EMW, 0, "Momentum transfer produces force per unit area."),
        ("Self-inductance of a solenoid increases if an iron core is inserted inside it.", "Iron has high relative permeability μ_r >> 1, increasing L = μ0 μ_r N² A / l.", P_EMI, 0, "L ∝ μ_r."),
        ("Motional EMF is induced in a rod moving parallel to a uniform magnetic field.", "Motional EMF ε = (v × B) · l is zero when v is parallel to B.", P_EMI, 3, "A is false (v × B = 0); R is true."),

        # Optics (14)
        ("A concave mirror always forms a real image of a real object.", "When an object is placed between the pole and principal focus of a concave mirror, it forms a virtual, erect, and magnified image.", P_RAY, 3, "A is false; R is true."),
        ("Total internal reflection occurs only when light travels from an optically denser medium to a rarer medium at angle of incidence greater than the critical angle.", "By Snell's law, sin(i_c) = n_rarer / n_denser < 1 is possible only when n_denser > n_rarer.", P_RAY, 0, "Requires denser → rarer and i > i_c."),
        ("Optical fibres can transmit light around bends without escaping.", "Core has a higher refractive index than cladding, ensuring repeated total internal reflection along the fibre.", P_RAY, 0, "n_core > n_cladding traps light."),
        ("Focal length of a convex lens is the same for red and violet light.", "Refractive index of glass is higher for violet light than for red light (dispersion), so f_red > f_violet.", P_RAY, 3, "A is false (chromatic aberration); R is true."),
        ("A magnifying glass produces maximum angular magnification when the final image is formed at the near point D.", "At near point, m = 1 + D/f, whereas at infinity m = D/f.", P_RAY, 0, "1 + D/f > D/f."),
        ("In a refracting telescope, the objective has a larger focal length and larger aperture than the eyepiece.", "Larger focal length increases magnifying power (f_o/f_e) and larger aperture gathers more light from faint stars.", P_RAY, 0, "Maximises brightness and magnification."),
        ("When a lens is cut vertically into two equal plano-convex lenses, the power of each half becomes half.", "Focal length of each plano-convex half doubles (f' = 2f), so power P' = 1/f' = P/2.", P_RAY, 0, "Power halves."),
        ("In YDSE, if the two slits are illuminated by two different lasers of different wavelengths, a stationary interference pattern is seen.", "Stationary interference requires coherent sources having identical frequency/wavelength and constant phase difference.", P_WAVE, 3, "A is false; R is true."),
        ("In YDSE, central fringe is always bright even when slits have unequal widths.", "At the centre of the screen, path difference between waves from the two slits is zero.", P_WAVE, 0, "Zero path difference guarantees constructive interference."),
        ("In single-slit diffraction, all maxima have equal intensity.", "Intensity of secondary maxima decreases rapidly as order increases away from the central maximum.", P_WAVE, 3, "A is false; R is true."),
        ("If the slit separation d in YDSE is made very large, interference fringes become too close to be resolved.", "Fringe width β = λD/d is inversely proportional to slit separation d.", P_WAVE, 0, "Large d makes β tiny."),
        ("According to Huygens' wave theory, light bends towards the normal when entering a denser medium because its speed decreases.", "Snell's law from Huygens' construction gives sin i / sin r = v1 / v2 > 1 when v2 < v1.", P_WAVE, 0, "Slower speed in denser medium bends wavefront toward normal."),
        ("Sun appears slightly flattened (oval) near the horizon at sunrise and sunset.", "Atmospheric refraction bends light from the lower edge of the Sun more than from the upper edge.", P_RAY, 0, "Differential atmospheric refraction."),
        ("In YDSE, phase difference of 2π corresponds to a path difference of λ.", "Δφ = (2π / λ) Δx.", P_WAVE, 0, "1 wavelength = 2π radians."),

        # Modern Physics & Semiconductors (24)
        ("The work function of a metal depends on the intensity of incident light.", "Work function φ0 is a characteristic property of the metal surface and is independent of incident radiation.", P_DUAL, 3, "A is false; R is true."),
        ("A photon has zero rest mass yet carries momentum.", "By relativity, massless particles travelling at c have momentum p = E/c = h/λ.", P_DUAL, 0, "Momentum is carried by electromagnetic energy."),
        ("Alkali metals like caesium are suitable for photoelectric cells operating with visible light.", "Caesium has a very low work function (~2.14 eV), so visible photons have enough energy to eject electrons.", P_DUAL, 0, "Low φ0 allows visible-light emission."),
        ("Two different metals A and B have work functions 2 eV and 4 eV. The slopes of their V0 vs ν graphs are identical.", "Slope of V0 vs ν graph is h/e, which is a universal constant independent of the metal.", P_DUAL, 0, "Parallel lines with different intercepts."),
        ("In Bohr's model, the radius of the 2nd orbit of hydrogen is four times the radius of the 1st orbit.", "Radius of nth Bohr orbit varies as r_n ∝ n².", P_ATOM, 0, "2² = 4."),
        ("Ionisation energy of He⁺ ion in ground state is equal to that of hydrogen atom.", "Ionisation energy of a hydrogen-like ion scales as 13.6 Z² eV, giving 54.4 eV for He⁺ (Z = 2).", P_ATOM, 3, "A is false (54.4 eV vs 13.6 eV); R is true."),
        ("Hydrogen spectrum consists of sharp discrete lines rather than a continuous band.", "Electrons in atoms occupy discrete quantised energy levels and emit photons only during transitions between these levels.", P_ATOM, 0, "Quantised energy levels produce line spectra."),
        ("De Broglie wavelength of an electron in the nth Bohr orbit equals 2πr_n / n.", "Standing matter wave condition requires circumference 2πr_n to accommodate n wavelengths.", P_ATOM, 0, "2πr_n = nλ."),
        ("Mass of a stable nucleus is always slightly less than the sum of the masses of its constituent free protons and neutrons.", "The missing mass (mass defect Δm) is converted into binding energy Δm c² that holds the nucleus together.", P_NUC, 0, "Binding energy accounts for mass defect."),
        ("Heavy nuclei like ²³⁸U have more neutrons than protons.", "At larger nuclear size, short-range nuclear force saturates while long-range proton–proton Coulomb repulsion grows, requiring extra neutrons for stability.", P_NUC, 0, "Extra neutrons dilute p–p repulsion and add nuclear attraction."),
        ("Energy released per nucleon is much greater in nuclear fusion than in chemical combustion.", "Nuclear binding energies are in MeV per nucleon, whereas chemical bond energies are only a few eV per atom.", P_NUC, 0, "Million-fold energy difference."),
        ("Nuclear force is strongest when two nucleons are separated by about 1–2 fm and drops rapidly to zero beyond a few femtometres.", "Nuclear force is a short-range attractive interaction with a repulsive core below ~0.8 fm.", P_NUC, 0, "Short-range nature."),
        ("Isobars have identical chemical properties.", "Chemical properties depend on atomic number Z (electron count), which differs among isobars.", P_NUC, 3, "A is false (isotopes have identical chemical properties, not isobars); R is true."),
        ("In a p-n junction diode, forward resistance is much smaller than reverse resistance.", "Forward bias narrows the depletion layer to allow easy majority-carrier flow, whereas reverse bias widens it to block majority carriers.", P_SEMI, 0, "Unidirectional conduction."),
        ("A silicon diode starts conducting significantly only above ~0.7 V in forward bias.", "Applied voltage must first overcome the built-in barrier potential (~0.7 V for Si) of the depletion region.", P_SEMI, 0, "Knee / threshold voltage."),
        ("In an n-type semiconductor, electrons are minority carriers.", "Pentavalent donor impurities contribute abundant conduction-band electrons, making electrons the majority carriers.", P_SEMI, 3, "A is false (electrons are majority carriers in n-type); R is true."),
        ("Germanium diodes have a lower cut-in voltage (~0.3 V) than silicon diodes (~0.7 V).", "Germanium has a smaller energy band gap (0.7 eV) than silicon (1.1 eV).", P_SEMI, 0, "Smaller E_g gives lower built-in potential."),
        ("In a half-wave rectifier fed with 50 Hz AC, the output ripple frequency is 100 Hz.", "A half-wave rectifier conducts only once per full AC cycle, so output ripple frequency equals input frequency (50 Hz).", P_SEMI, 3, "A is false (50 Hz for half-wave, 100 Hz for full-wave); R is true."),
        ("Doping silicon with Boron creates a p-type semiconductor.", "Boron is trivalent (3 valence electrons), creating an electron deficiency (hole) per dopant atom.", P_SEMI, 0, "Group 13 acceptors create p-type."),
        ("Doping silicon with Phosphorus creates an n-type semiconductor.", "Phosphorus is pentavalent (5 valence electrons), donating an extra conduction electron per dopant atom.", P_SEMI, 0, "Group 15 donors create n-type."),
        ("Energy band gap in conductors is zero.", "In metals, the conduction band and valence band overlap (or valence band is partially filled).", P_SEMI, 0, "Free electrons are available at all temperatures."),
        ("Reverse saturation current of a p-n diode increases sharply if temperature rises.", "Higher thermal energy generates more minority electron–hole pairs.", P_SEMI, 0, "Minority concentration controls reverse current."),
        ("A p-n junction diode can be used to convert alternating current (AC) into pulsating direct current (DC).", "A diode conducts strongly in forward bias and blocks current in reverse bias.", P_SEMI, 0, "Rectification property."),
        ("At room temperature, an intrinsic silicon crystal has far fewer free electrons than a copper wire of the same volume.", "In intrinsic silicon, electrons must be thermally excited across a 1.1 eV band gap, whereas copper has overlapping bands.", P_SEMI, 0, "n_i ~ 10¹⁶ m⁻³ vs n_Cu ~ 10²⁸ m⁻³."),
    ]
    return [ar(a, r, ch, idx, s) for a, r, ch, idx, s in data]
